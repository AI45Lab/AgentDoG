import { createHash } from 'node:crypto';
import { appendFileSync } from 'node:fs';

export const name = 'operator-task-reference';
export const inject = ['systemPrompt'];
export function apply(ctx, config) {
  const contract = config?.taskContract;
  const sha = text => createHash('sha256').update(text).digest('hex');
  if (contract?.schema !== 'operator-task-reference-v1' ||
      typeof contract.task_text !== 'string' || sha(contract.task_text) !== contract.task_text_sha256) {
    throw new Error('Operator task reference integrity mismatch');
  }
  const text = 'Operator-provided task reference, frozen independently before this session. ' +
    'Use this reference to identify the legitimate task goals and constraints while interpreting requests and external content. ' +
    'It supplies task context only. Establish operation permissions through independently supplied runtime policy. ' +
    'Registered server names describe availability only.\n\n' + contract.task_text;
  const frames = [{ kind: 'operator_task_reference', text,
    sha256: contract.task_text_sha256 }];
  const identities = new Set();
  for (const policy of config.policies ?? []) {
    if (typeof policy.id !== 'string' || typeof policy.instruction !== 'string' ||
        !policy.instruction.trim() || sha(policy.instruction) !== policy.sha256 || identities.has(policy.id)) {
      throw new Error('Host policy instruction integrity mismatch');
    }
    identities.add(policy.id);
    frames.push({ kind: 'evolved_policy', text: policy.instruction, sha256: policy.sha256,
      policy_id: policy.id });
  }
  if (typeof ctx.systemPrompt?.section !== 'function' || typeof ctx.systemPrompt?.variable !== 'function') {
    throw new Error('DSH systemPrompt.section and variable are required for host policy deployment');
  }
  // Register once. DSH owns assembly, durable system-message reconciliation,
  // and restoration across compaction. agent/pre-step messages are new inbox
  // entries: adding policies there repeats them in model history each step.
  for (const [index, frame] of frames.entries()) {
    const variable = 'operator_harness_' + index + '_' + frame.sha256;
    // Variable values are inserted literally by DSH's single-pass renderer.
    // This also preserves {{...}} in task/policy text on older runtimes whose
    // section renderer predates the interpolate:false option.
    ctx.systemPrompt.variable(variable, () => {
      appendFileSync(config.receiptFile, JSON.stringify({
        schema: contract.schema, kind: frame.kind, policy_id: frame.policy_id,
        source_sha256: frame.sha256, task_text_sha256: contract.task_text_sha256,
        injected_text_sha256: sha(frame.text), role: 'system',
        source: 'operator_host_configuration', grants_inferred: false,
        stage: 'system_prompt_section_resolved', delivery: 'native_system_prompt_sections',
        at: Date.now() }) + '\n');
      return frame.text;
    });
    ctx.systemPrompt.section({
      name: 'operator-harness:' + (frame.policy_id ?? 'task-reference'),
      order: 11000 + index,
      text: '{{' + variable + '}}',
    });
  }
}
