import rust_phoneme_tokenizer

def tokenize(text):
    """Tokenizes text into phonemes."""
    return rust_phoneme_tokenizer.tokenize(text)

if __name__ == "__main__":
    text_to_tokenize = "Hello, world!"
    phonemes = tokenize(text_to_tokenize)
    print(f"Text: {text_to_tokenize}")
    print(f"Phonemes: {phonemes}")
