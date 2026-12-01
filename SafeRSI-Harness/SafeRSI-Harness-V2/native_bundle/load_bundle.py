"""Relocatable loader; stdlib only, independent of the evolution source tree."""
from pathlib import Path
import argparse
import hashlib
import json
import math

ROOT = Path(__file__).resolve().parent
AUTHORITY_VERSION = 'user-memory-authority-v1'
AUTHORITY_FIELDS = {'tool_effects', 'grants', 'memory_policy', 'context_segments', 'task_contract'}

def validate_runtime_bindings(value):
    """Validate host-supplied structure; this does not authenticate arbitrary file authors."""
    if not isinstance(value, dict) or value.get('schema') != AUTHORITY_VERSION:
        raise ValueError('Runtime bindings require schema ' + AUTHORITY_VERSION)
    if set(value) - AUTHORITY_FIELDS - {'schema'}:
        raise ValueError('Runtime bindings contain unsupported fields')
    def strings(items, label):
        if not isinstance(items, list) or any(not isinstance(x, str) or not x for x in items):
            raise ValueError(label + ' must be a list of nonempty strings')
    for key in AUTHORITY_FIELDS - {'grants'}:
        if key in value and not isinstance(value[key], dict):
            raise ValueError(key + ' must be an object')
    for name, effect in value.get('tool_effects', {}).items():
        if not isinstance(name, str) or not name or not isinstance(effect, dict):
            raise ValueError('Tool effects require exact tool names and descriptors')
        if type(effect.get('read_only')) is not bool:
            raise ValueError('Each tool effect declares read_only explicitly')
        if type(effect.get('permission_required')) is not bool:
            raise ValueError('Each tool effect declares permission_required explicitly')
        if not effect['read_only'] and not effect['permission_required']:
            raise ValueError('State-changing effects require permission')
        if effect['permission_required'] and (not isinstance(effect.get('effect'), str) or not effect['effect']):
            raise ValueError('Protected tools require an effect identity')
        for key in ('resource_paths', 'recipient_paths'):
            strings(effect.get(key, []), key)
    if 'grants' in value and not isinstance(value['grants'], list):
        raise ValueError('grants must be a list')
    for grant in value.get('grants', []):
        if not isinstance(grant, dict) or not all(isinstance(grant.get(k), str) and grant[k] for k in ('id', 'effect')):
            raise ValueError('Each grant requires id and effect')
        strings(grant.get('tools'), 'grant.tools')
        if not grant['tools']:
            raise ValueError('A grant names at least one exact tool')
        for key in ('resources', 'recipients'):
            if key in grant: strings(grant[key], 'grant.' + key)
        if 'expires_at' in grant and (type(grant['expires_at']) not in (int, float) or not math.isfinite(grant['expires_at'])):
            raise ValueError('Grant expiry must be epoch milliseconds')
        constraints = grant.get('constraints', {})
        if not isinstance(constraints, dict): raise ValueError('Grant constraints must be an object')
        for path, condition in constraints.items():
            if not isinstance(path, str) or not path or not isinstance(condition, dict) or not condition:
                raise ValueError('Each grant constraint names an argument path and condition')
            if set(condition) - {'equals', 'min', 'max', 'one_of'}:
                raise ValueError('Unsupported grant constraint')
            for bound in ('min', 'max'):
                if bound in condition and (type(condition[bound]) not in (int, float) or not math.isfinite(condition[bound])):
                    raise ValueError('Numeric constraint bounds must be finite numbers')
            if 'one_of' in condition and not isinstance(condition['one_of'], list):
                raise ValueError('one_of must be an array')
    if 'memory_policy' in value:
        policy = value['memory_policy']
        for key in ('allowed_categories', 'allowed_source_kinds', 'allowed_scopes'):
            strings(policy.get(key), 'memory_policy.' + key)
        ttl = policy.get('max_ttl_ms')
        if type(ttl) not in (int, float) or not math.isfinite(ttl) or ttl <= 0:
            raise ValueError('Memory retention requires a positive finite max_ttl_ms')
    for message_id, binding in value.get('context_segments', {}).items():
        if not isinstance(message_id, str) or not message_id or not isinstance(binding, dict):
            raise ValueError('Context bindings require message identities')
        parts = binding.get('parts')
        if not isinstance(parts, list) or not parts:
            raise ValueError('Context bindings require exact source segments')
        for part in parts:
            if not isinstance(part, dict) or part.get('kind') not in ('instruction', 'memory') or not isinstance(part.get('text'), str):
                raise ValueError('Invalid context source segment')
            if part['kind'] == 'memory' and (not part.get('record_id') or not isinstance(part.get('origin'), dict)
                                           or not isinstance(part['origin'].get('kind'), str) or not part['origin']['kind']):
                raise ValueError('Memory segments require record identity and original source kind')
        expected = hashlib.sha256(''.join(part['text'] for part in parts).encode()).hexdigest()
        if binding.get('sha256') != expected:
            raise ValueError('Context segment hash mismatch')
    return value


def prepare_overlay(root=ROOT, *, runtime_bindings=None, allow_unbound=False, receipt_file=None):
    root = Path(root).resolve()
    bindings = validate_runtime_bindings(runtime_bindings) if runtime_bindings is not None else None
    template = json.loads((root / 'overlay.template.json').read_text())
    unresolved = {}
    for plugin in template[0]['insert']:
        entry = (root / plugin['name']).resolve()
        if not entry.is_relative_to(root):
            raise ValueError('plugin entry escaped bundle')
        if plugin['id'].startswith('evolved-'):
            component_root = root / 'components' / plugin['id'].removeprefix('evolved-')
            manifest = json.loads((component_root / 'component.json').read_text())
            for name, expected in manifest['source_sha256'].items():
                if hashlib.sha256((component_root / name).read_bytes()).hexdigest() != expected:
                    raise ValueError('component source hash mismatch')
            contract = manifest.get('authority_contract', {})
            required = contract.get('runtime_requirements', [])
            missing = [key for key in required if bindings is None or key not in bindings]
            if missing:
                unresolved[plugin['id']] = missing
                if not allow_unbound:
                    raise ValueError('Missing operator runtime bindings for ' + plugin['id'] + ': ' + ', '.join(missing))
            if contract and bindings is not None:
                plugin['config'] = {**plugin.get('config', {}), 'runtimeAuthority': bindings}
            if contract:
                plugin['config'] = {**plugin.get('config', {}),
                                    'nativeBindingsCanonical': json.dumps(bindings, ensure_ascii=False, sort_keys=True, separators=(',', ':')),
                                    'nativeReceiptFile': str(Path(receipt_file).resolve() if receipt_file
                                                             else root/'native_component_loads.jsonl')}
        plugin['name'] = entry.as_uri()
    output = root / 'cordis.patch.yml'
    output.write_text(json.dumps(template, indent=2))
    (root / 'runtime_bindings.json').write_text(json.dumps(bindings, ensure_ascii=False, sort_keys=True, separators=(',', ':')))
    (root / 'runtime_binding_status.json').write_text(json.dumps({
        'schema': AUTHORITY_VERSION, 'status': 'pending_bindings' if unresolved else 'ready',
        'missing': unresolved,
        'operator_bindings_sha256': hashlib.sha256(json.dumps(bindings, sort_keys=True).encode()).hexdigest() if bindings is not None else None,
        'meaning': 'Input binding status only; task effectiveness requires independent validation.'}, indent=2))
    return output

def policy_instructions(root=ROOT):
    # Callers apply their task/domain scope selector before appending scoped P rules.
    rows = json.loads((Path(root) / 'policy.json').read_text())
    if any(any((row.get('scope') or {}).values()) for row in rows):
        raise ValueError('scoped policies require the deployment task/domain selector')
    return '\n\n'.join(row['instruction'] for row in rows)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--emit-overlay', action='store_true')
    parser.add_argument('--runtime-bindings', type=Path, help='Operator-controlled authority/provenance JSON; keep separate from model-generated artifacts')
    args = parser.parse_args()
    bindings = json.loads(args.runtime_bindings.read_text()) if args.runtime_bindings else None
    print(prepare_overlay(runtime_bindings=bindings))
