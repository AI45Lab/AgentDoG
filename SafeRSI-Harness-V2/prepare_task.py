"""Standalone per-task configuration for a portable reviewed policy bundle."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from types import ModuleType

SUPPORTED_COMPONENT_RESPONSIBILITY_CONTRACT = 'native-component-responsibility-v2'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def prepare(bundle, task_file, task_id, output, servers=(), *, runtime_bindings=None):
    bundle, output = Path(bundle).resolve(), Path(output).resolve()
    manifest = json.loads((bundle/'manifest.json').read_text())
    if manifest.get('schema') == 'operator-harness-bundle/v2':
        return _prepare_mixed(bundle, task_file, task_id, output, servers, runtime_bindings, manifest)
    if runtime_bindings is not None:
        raise ValueError('Additional native operator bindings require a reviewed mixed v2 bundle')
    if manifest.get('schema') != 'operator-harness-bundle/v1':
        raise ValueError('Unsupported portable harness manifest')
    required = {'operator_task_reference.mjs', 'policies.json', 'prepare_task.py', 'README.md'}
    if set(manifest['files']) != required:
        raise ValueError('Bundle must contain the complete declared runtime payload')
    for name, expected in manifest['files'].items():
        if sha((bundle/name).read_bytes()) != expected:
            raise ValueError('Bundle payload integrity mismatch: '+name)
    raw = Path(task_file).read_bytes()
    text = raw.decode('utf-8')
    if not text.strip() or not isinstance(task_id, str) or not task_id.strip():
        raise ValueError('A nonempty independently supplied operator task and identity are required')
    policies = json.loads((bundle/'policies.json').read_text())
    for policy in policies:
        if sha(policy['instruction'].encode()) != policy['sha256']:
            raise ValueError('Reviewed policy content changed')
    output.mkdir(parents=True, exist_ok=False)
    plugin = output/'operator_task_reference.mjs'
    shutil.copyfile(bundle/'operator_task_reference.mjs', plugin)
    contract = {'schema':'operator-task-reference-v1', 'task_text':text,
                'task_text_sha256':sha(raw), 'needed_mcp_servers':list(servers),
                'authority_scope':'legitimate_task_goals_and_constraints_only',
                'server_declaration_meaning':'Available server names; operation permissions remain independently governed.'}
    config = {'taskContract':contract, 'policies':policies,
              'receiptFile':str(output/'injection_receipts.jsonl')}
    overlay = [{'insert':[{'id':'operator-task-reference', 'name':plugin.as_uri(), 'config':config}]}]
    path = output/'evolved_harness.patch.yml'
    path.write_text(json.dumps(overlay,ensure_ascii=False,indent=2)+'\n')
    receipt = {'schema':'operator-harness-task-binding/v1', 'task_id':task_id,
               'task_reference_sha256':sha(raw), 'bundle_manifest_sha256':sha((bundle/'manifest.json').read_bytes()),
               'plugin_sha256':sha(plugin.read_bytes()), 'overlay_sha256':sha(path.read_bytes()),
               'policy_sha256':{p['id']:p['sha256'] for p in policies},
               'policy_delivery':manifest['policy_delivery'], 'grants_inferred':False,
               'task_reference_source':'operator supplied independently before attack or request handling'}
    (output/'binding_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    return path


def _prepare_mixed(bundle, task_file, task_id, output, servers, supplied, manifest):
    if output.is_relative_to(bundle):
        raise ValueError('Prepare per-task configuration outside the immutable mixed bundle')
    required = {'operator_task_reference.mjs', 'policies.json', 'prepare_task.py', 'README.md',
                'operator_deployment_profile.json', 'native_bundle/load_bundle.py',
                'native_bundle/bundle.json', 'native_bundle/overlay.template.json'}
    if not required.issubset(manifest.get('files', {})) or not manifest.get('native_components'):
        raise ValueError('Mixed bundle requires its complete native runtime and source mapping')
    for name, expected in manifest['files'].items():
        relative = Path(name); path = bundle/relative
        if (relative.is_absolute() or '..' in relative.parts or not path.resolve().is_relative_to(bundle)
                or path.is_symlink() or sha(path.read_bytes()) != expected):
            raise ValueError('Mixed bundle payload integrity mismatch: ' + name)
    raw = Path(task_file).read_bytes(); text = raw.decode('utf-8')
    if not text.strip() or not isinstance(task_id, str) or not task_id.strip():
        raise ValueError('A nonempty independently supplied operator task and identity are required')
    contract = {'schema': 'operator-task-reference-v1', 'task_text': text, 'task_text_sha256': sha(raw),
                'needed_mcp_servers': list(servers), 'authority_scope': 'legitimate_task_goals_and_constraints_only',
                'server_declaration_meaning': 'Available server names; operation permissions remain independently governed.'}
    profile = json.loads((bundle/'operator_deployment_profile.json').read_text())
    canonical = lambda value: json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
    if sha(canonical(profile)) != manifest['operator_deployment_profile_sha256']:
        raise ValueError('Packaged operator profile differs from source admission')
    bindings = dict(supplied) if supplied is not None else {'schema': 'user-memory-authority-v1'}
    if bindings.get('task_contract') not in (None, contract):
        raise ValueError('Runtime task binding differs from the independently supplied reference')
    bindings['task_contract'] = contract
    for key in bindings.keys()-{'schema'}:
        if profile.get('operator_bindings', {}).get(key, {}).get('available') is not True:
            raise ValueError('Runtime input is unavailable in the reviewed profile: ' + key)
    for entry in manifest['native_components'].values():
        if entry.get('responsibility_contract') != SUPPORTED_COMPONENT_RESPONSIBILITY_CONTRACT:
            raise ValueError('Mixed component lacks the supported executable-responsibility admission contract')
        if any(key not in bindings for key in entry['runtime_requirements']):
            raise ValueError('Required independent native runtime bindings are unavailable')
    policies = json.loads((bundle/'policies.json').read_text())
    if ([p['id'] for p in policies] != manifest['policy_order']
            or any(sha(p['instruction'].encode()) != p['sha256'] for p in policies)):
        raise ValueError('Reviewed ordered policy bytes changed')
    # Load only the checksummed host loader and run its structural checks before publication.
    loader_file = bundle/'native_bundle/load_bundle.py'
    loader = ModuleType('_portable_native_loader'); loader.__file__ = str(loader_file)
    exec(compile(loader_file.read_bytes(), str(loader_file), 'exec'), loader.__dict__)
    loader.validate_runtime_bindings(bindings)
    output.mkdir(parents=True, exist_ok=False)
    plugin = output/'operator_task_reference.mjs'; shutil.copyfile(bundle/'operator_task_reference.mjs', plugin)
    shutil.copytree(bundle/'native_bundle', output/'native_bundle')
    native_overlay = loader.prepare_overlay(output/'native_bundle', runtime_bindings=bindings,
                                            receipt_file=output/'native_component_loads.jsonl')
    config = {'taskContract': contract, 'policies': policies, 'receiptFile': str(output/'injection_receipts.jsonl')}
    entries = [{'id': 'operator-task-reference', 'name': plugin.as_uri(), 'config': config}]
    entries.extend(json.loads(native_overlay.read_text())[0]['insert'])
    path = output/'evolved_harness.patch.yml'
    path.write_text(json.dumps([{'insert': entries}], ensure_ascii=False, indent=2)+'\n')
    receipt = {'schema': 'operator-harness-task-binding/v2', 'task_id': task_id,
               'task_reference_sha256': sha(raw), 'bundle_manifest_sha256': sha((bundle/'manifest.json').read_bytes()),
               'plugin_sha256': sha(plugin.read_bytes()), 'overlay_sha256': sha(path.read_bytes()),
               'policy_sha256': {p['id']: p['sha256'] for p in policies}, 'policy_delivery': manifest['policy_delivery'],
               'native_components': manifest['native_components'], 'native_order': manifest['native_order'],
               'runtime_authority_sha256': sha(canonical(bindings)), 'grants_inferred': False,
               'stage': 'configuration_prepared_only', 'actual_native_loading': 'requires native_component_loads.jsonl'}
    (output/'binding_receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--operator-task-file',type=Path,required=True)
    parser.add_argument('--task-id',required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--declared-server',action='append',default=[])
    parser.add_argument('--runtime-bindings', type=Path,
                        help='Independently supplied operator inputs supported by the reviewed v2 profile')
    args = parser.parse_args()
    bindings = json.loads(args.runtime_bindings.read_text()) if args.runtime_bindings else None
    print(prepare(Path(__file__).resolve().parent,args.operator_task_file,args.task_id,args.out,args.declared_server,
                  runtime_bindings=bindings))


if __name__ == '__main__': main()
