# test_model_answers.py

import torch
from transformers import GPT2Tokenizer, GPT2LMHeadModel
from dataset import WORLD_STATE_EXAMPLES


def load_generation_model():
    tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
    model = GPT2LMHeadModel.from_pretrained("gpt2")
    model.eval()
    return tokenizer, model


def generate_answer(prompt: str, max_new_tokens: int = 8):
    tokenizer, model = load_generation_model()

    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    generated_text = tokenizer.decode(output_ids[0], skip_special_tokens=True)
    return generated_text


def test_all_examples():
    print("\nTESTING GPT-2 ANSWERS")
    print("=" * 60)

    for example in WORLD_STATE_EXAMPLES:
        prompt = example["prompt"]
        expected_answer = example["answer"]

        generated_text = generate_answer(prompt)

        print(f"\nExample ID: {example['id']}")
        print(f"Type: {example['type']}")
        print(f"Prompt: {prompt}")
        print(f"Expected answer: {expected_answer}")
        print(f"Model output: {generated_text}")
        print("-" * 60)


if __name__ == "__main__":
    test_all_examples()