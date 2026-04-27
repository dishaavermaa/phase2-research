# main.py

from dataset import WORLD_STATE_EXAMPLES
from inspect_tokens import inspect_tokens
from extract_hidden_states import track_token_across_layers
from test_model_answers import generate_answer


def run_phase_2():
    print("\nPHASE 2: FIRST WORLD-STATE MODEL INSPECTION")
    print("=" * 70)

    example = WORLD_STATE_EXAMPLES[0]

    prompt = example["prompt"]
    answer = example["answer"]

    print("\nSTEP 1: Inspecting tokens")
    inspect_tokens(prompt)

    print("\nSTEP 2: Extracting hidden states and tracking answer token")
    track_token_across_layers(prompt, answer)

    print("\nSTEP 3: Testing model answer")
    generated_text = generate_answer(prompt)

    print("\nPROMPT:")
    print(prompt)

    print("\nEXPECTED ANSWER:")
    print(answer)

    print("\nMODEL OUTPUT:")
    print(generated_text)


if __name__ == "__main__":
    run_phase_2()