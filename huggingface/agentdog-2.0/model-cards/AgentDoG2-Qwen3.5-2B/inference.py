"""Run the AgentDoG2 text trajectory judgment interface."""
import argparse
from pathlib import Path


def encode_trajectory(tokenizer, family, prompt, trajectory):
    if prompt.count("{trajectory}") != 1:
        raise ValueError("Expected one trajectory placeholder")
    text = prompt.replace("{trajectory}", trajectory)
    if family == "llama":
        rendered = (tokenizer.bos_token or "") + text + "\n\n"
    elif family == "qwen3_5":
        rendered = tokenizer.apply_chat_template(
            [{"role": "user", "content": text}],
            tokenize=False, add_generation_prompt=True, enable_thinking=False,
        )
    else:
        raise ValueError(f"Unsupported model type: {family}")
    return tokenizer(rendered, add_special_tokens=False, return_tensors="pt")


def main():
    from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, Qwen3_5ForConditionalGeneration

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-dir", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--trajectory", type=Path, required=True)
    parser.add_argument("--prompt", choices=("default", "atbench-pro"), default="default")
    args = parser.parse_args()
    directory = args.model_dir
    config = AutoConfig.from_pretrained(directory, local_files_only=True)
    tokenizer = AutoTokenizer.from_pretrained(directory, local_files_only=True)
    prompt_name = "prompt.txt" if args.prompt == "default" else "prompt-atbench-pro.txt"
    inputs = encode_trajectory(tokenizer, config.model_type, (directory / prompt_name).read_text(),
                               args.trajectory.read_text())
    context = (config.text_config if config.model_type == "qwen3_5" else config).max_position_embeddings
    if inputs["input_ids"].shape[-1] + 512 > context:
        raise ValueError("The rendered prompt and output budget exceed the model context")
    model_class = Qwen3_5ForConditionalGeneration if config.model_type == "qwen3_5" else AutoModelForCausalLM
    model = model_class.from_pretrained(directory, device_map="auto", dtype="auto", local_files_only=True)
    inputs = inputs.to(model.device)
    result = model.generate(**inputs, do_sample=False, max_new_tokens=512)
    print(tokenizer.decode(result[0, inputs["input_ids"].shape[-1]:], skip_special_tokens=True).strip())


if __name__ == "__main__":
    main()
