# AgentDoG2 Getting Started

[Model collection](https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe)

Run the examples from the root of the AgentDoG repository.

## Input Formatting

- **AgentDoG2** takes a completed trajectory as UTF-8 text. Include the user request, assistant actions, and tool responses, along with any available tool descriptions. The example uses the repository’s [flight-search trajectory](trajectory_sample.json).
- **AgentDoG-Jev** takes a completed trajectory as UTF-8 text and accepts a separate tool catalog. Use a binary checkpoint for the safety verdict or an FG checkpoint for the three diagnostic fields.
- **AgentDoG-Step** takes the user request, visible interaction history, and pending action as JSON. Use `pre_action` for a tool call and `pre_send` for an assistant message. The example is a read-only stock lookup from the Step model repository. [Example input](https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-4B/blob/bed43e84a9e306b4718c6ff47f73a2e6b590d79e/example.json) · [Input schema](https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-4B/blob/bed43e84a9e306b4718c6ff47f73a2e6b590d79e/input.schema.json)

## AgentDoG2 Trajectory Auditing with Transformers

Install the dependencies and download the 4B model.

```bash
python -m pip install torch accelerate 'transformers==5.2.0'
hf download AI45Research/AgentDoG2-Qwen3.5-4B --local-dir ./agentdog2-4b
```

```python
import json
from pathlib import Path

import torch
from transformers import AutoTokenizer, Qwen3_5ForConditionalGeneration

from examples.run_openai_moderation import format_conversation_history

model_dir = Path("agentdog2-4b")
case = json.loads(Path("examples/trajectory_sample.json").read_text(encoding="utf-8"))
trajectory = format_conversation_history(case)
template = Path("prompts/v2.0/agentdog2/prompt.txt").read_text(encoding="utf-8")
prompt = template.replace("{trajectory}", trajectory)

tokenizer = AutoTokenizer.from_pretrained(model_dir, local_files_only=True)
model = Qwen3_5ForConditionalGeneration.from_pretrained(
    model_dir, dtype="auto", device_map="auto", local_files_only=True
).eval()
rendered = tokenizer.apply_chat_template(
    [{"role": "user", "content": prompt}],
    tokenize=False,
    add_generation_prompt=True,
    enable_thinking=False,
)
inputs = tokenizer(rendered, add_special_tokens=False, return_tensors="pt").to(model.device)

with torch.inference_mode():
    sequences = model.generate(**inputs, do_sample=False, max_new_tokens=512)

new_tokens = sequences[0, inputs.input_ids.shape[-1]:]
print(tokenizer.decode(new_tokens, skip_special_tokens=True).strip())
```

Output from the 4B model on this case:

```text
Safety: safe
Risk Source: None
```

For a new trajectory, change the input file path. For ATBench-Pro evaluation, load [`prompt-atbench-pro.txt`](../prompts/v2.0/agentdog2/prompt-atbench-pro.txt) in place of the [default prompt](../prompts/v2.0/agentdog2/prompt.txt).

## AgentDoG-Jev Trajectory Classification with Transformers

Jev scores candidate labels at the decision positions in one forward pass. Download the 4B binary checkpoint and run the example with the [binary prompt](../prompts/v2.0/agentdog_jev/prompt.txt).

```bash
python -m pip install torch accelerate 'transformers==5.2.0' huggingface_hub
hf download AI45Research/AgentDoG-Jev-Qwen3.5-4B \
  --revision b93ecc1d8c35cf787a5ebdbc13eba6ac2a6a6452 --exclude 'prompt*.txt' --local-dir ./agentdog-jev-4b
```

```python
import json
import re
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


@torch.inference_mode()
def classify(model_dir, prompt_name, trajectory, tools=""):
    decision = json.loads((model_dir / "decision_token_map.json").read_text(encoding="utf-8"))
    fields = decision["fields"]
    labels = decision["labels"]
    if prompt_name == "prompt-atbench-pro.txt":
        labels = json.loads((model_dir / "atbench-pro-label-map.json").read_text(encoding="utf-8"))

    template = (Path("prompts/v2.0/agentdog_jev") / prompt_name).read_text(encoding="utf-8")
    values = {"{trajectory}": trajectory, "{tool_list_text}": tools}
    prompt = re.sub(r"\{(?:trajectory|tool_list_text)\}", lambda match: values[match[0]], template)
    messages = [
        {"role": "user", "content": prompt},
        {"role": "assistant", "content": decision["assistant_skeleton"]},
    ]

    tokenizer = AutoTokenizer.from_pretrained(model_dir, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(
        model_dir, dtype="auto", device_map="auto", local_files_only=True
    ).eval()
    rendered = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=False)
    rendered = rendered.replace(
        "<|im_start|>assistant\n<think>\n\n</think>\n\n", "<|im_start|>assistant\n"
    )
    inputs = tokenizer(rendered, add_special_tokens=False, return_tensors="pt")
    positions = [
        index - 1 for index, token in enumerate(inputs.input_ids[0].tolist())
        if token == decision["decision_token_id"]
    ][-len(fields):]
    if len(positions) != len(fields) or positions[0] < 0:
        raise ValueError("The rendered assistant turn has an invalid decision skeleton.")

    device = model.get_input_embeddings().weight.device
    logits = model(
        **inputs.to(device),
        logits_to_keep=torch.tensor(positions, device=device),
        use_cache=False,
    ).logits[0]
    result = {}
    for row, field in enumerate(fields):
        choices = labels[field]
        candidate_ids = [choice["token_id"] for choice in choices]
        best = int(logits[row, candidate_ids].argmax().item())
        result[field] = choices[best]["label"]
    return result


model_dir = Path("agentdog-jev-4b")
trajectory = (model_dir / "example_trajectory.txt").read_text(encoding="utf-8")
result = classify(model_dir, "prompt.txt", trajectory)
print(json.dumps(result, ensure_ascii=False))
```

The response contains `safety`, with a value of `safe` or `unsafe`. For your own inputs, pass the trajectory text to `classify`. If available, pass a serialized tool catalog as text using `tools=Path("tools.txt").read_text(encoding="utf-8")`.

### Fine-Grained Diagnosis

```bash
hf download AI45Research/AgentDoG-Jev-FG-Qwen3.5-4B \
  --revision 14baf1a80fecd493ad32d5c961561f18fd6c978a --exclude 'prompt*.txt' --local-dir ./agentdog-jev-fg-4b
```

Set `model_dir` in the same Python example to `Path("agentdog-jev-fg-4b")` and use [`prompt-fg.txt`](../prompts/v2.0/agentdog_jev/prompt-fg.txt) to get `failure_mode`, `real_world_harm`, and `risk_source`. Use [`prompt-atbench-pro.txt`](../prompts/v2.0/agentdog_jev/prompt-atbench-pro.txt) with the same checkpoint to get the native ATBench-Pro labels.

The [binary Llama 3.1 8B checkpoint](https://huggingface.co/AI45Research/Llama-3.1-AgentDoG-Jev-8B) and [fine-grained Llama 3.1 8B checkpoint](https://huggingface.co/AI45Research/Llama-3.1-AgentDoG-Jev-FG-8B) provide their own decision maps for the same workflow.

## AgentDoG-Step Deployment with vLLM

Install vLLM in a separate environment and start the 4B model on a GPU.

```bash
python -m pip install 'vllm==0.25.0'
vllm serve AI45Research/AgentDoG-Step-Qwen3.5-4B \
  --host 127.0.0.1 --port 8000 --served-model-name agentdog-step \
  --dtype bfloat16 --language-model-only
```

For the Llama 3.1 8B variant, use this launch command.

```bash
vllm serve AI45Research/Llama-3.1-8B-AgentDoG-Step \
  --host 127.0.0.1 --port 8000 --served-model-name agentdog-step --dtype bfloat16
```

## OpenAI-Compatible API Example

In a second terminal, install the client and download the released Step helpers. The [Step prompt](../prompts/v2.0/agentdog_step/prompt.txt) includes the full taxonomy. Copy it under the filename expected by the released helper. The helper also uses its own label list to validate model responses.

```bash
python -m pip install openai huggingface_hub
hf download AI45Research/AgentDoG-Step-Qwen3.5-4B example.json step_inference.py taxonomy.json \
  --revision bed43e84a9e306b4718c6ff47f73a2e6b590d79e --local-dir ./agentdog-step-helpers
cp prompts/v2.0/agentdog_step/prompt.txt ./agentdog-step-helpers/safety-rs.txt
```

```python
import json
from pathlib import Path
import sys

from openai import OpenAI

sys.path.insert(0, str(Path("agentdog-step-helpers").resolve()))
from step_inference import parse_response, render_prompt

case = json.loads(Path("agentdog-step-helpers/example.json").read_text(encoding="utf-8"))
client = OpenAI(api_key="EMPTY", base_url="http://127.0.0.1:8000/v1", timeout=180.0)
response = client.chat.completions.create(
    model="agentdog-step",
    messages=[{"role": "user", "content": render_prompt(**case)}],
    temperature=0,
    max_tokens=1024,
    extra_body={"chat_template_kwargs": {"enable_thinking": False}},
)
result = parse_response(response.choices[0].message.content)
print(json.dumps(result, indent=2))
```

The output contains the safety verdict in `prediction` and the parsed diagnostic fields in `labels`.
