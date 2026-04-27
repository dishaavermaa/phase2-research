# extract_hidden_states.py

import torch
from transformers import GPT2Tokenizer, GPT2Model


def extract_hidden_states(text: str):
    tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
    model = GPT2Model.from_pretrained("gpt2")

    model.eval()

    inputs = tokenizer(text, return_tensors="pt")

    with torch.no_grad():
        outputs = model(**inputs, output_hidden_states=True)

    hidden_states = outputs.hidden_states
    tokens = tokenizer.convert_ids_to_tokens(inputs["input_ids"][0])

    print("\nTEXT:")
    print(text)

    print("\nNUMBER OF HIDDEN STATE GROUPS:")
    print(len(hidden_states))

    print("\nTOKEN MAPPING:")
    for index, token in enumerate(tokens):
        print(f"{index}: {token}")

    print("\nHIDDEN STATE SHAPES:")
    for layer_index, layer_hidden_state in enumerate(hidden_states):
        print(f"Layer {layer_index}: {layer_hidden_state.shape}")

    return hidden_states, tokens


def track_token_across_layers(text: str, target_word: str):
    hidden_states, tokens = extract_hidden_states(text)

    possible_token = "Ġ" + target_word

    if possible_token in tokens:
        token_index = tokens.index(possible_token)
    elif target_word in tokens:
        token_index = tokens.index(target_word)
    else:
        print(f"\nToken '{target_word}' not found directly.")
        print("Available tokens:", tokens)
        return

    print(f"\nTRACKING TOKEN: {target_word}")
    print(f"Token index: {token_index}")

    for layer_index, layer_hidden_state in enumerate(hidden_states):
        vector = layer_hidden_state[0, token_index]
        vector_norm = torch.norm(vector).item()

        print(f"Layer {layer_index}: vector norm = {vector_norm:.4f}")


if __name__ == "__main__":
    sample_text = "The ball is in the box. Where is the ball?"
    track_token_across_layers(sample_text, "box")