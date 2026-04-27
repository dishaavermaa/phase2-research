from transformers import GPT2Tokenizer
print("SCRIPT STARTED")
def inspect_tokens(text: str):
    tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
    inputs = tokenizer(text, return_tensors="pt")
    token_ids = inputs["input_ids"][0]
    tokens = tokenizer.convert_ids_to_tokens(token_ids)
    print("\nTEXT:")
    print(text)
    print("\nTOKENS:")
    for index, token in enumerate(tokens):
        print(f"{index}: {token}")

if __name__ == "__main__":
    print("RUNNING MAIN")

    sample_text = "The ball is in the box. Where is the ball?"
    inspect_tokens(sample_text)