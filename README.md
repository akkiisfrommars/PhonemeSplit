# Phoneme Tokenizer

A fast and efficient tokenizer that converts text into phonemes using a grapheme-to-phoneme model. Built with a Rust core and exposed via Python bindings for seamless integration into your projects.

## Features

*   Grapheme-to-phoneme conversion
*   High-performance Rust core with Python API
*   Support for configurable phonetic alphabets

## Setup

1.  Install `maturin`:
    ```bash
    pip install maturin
    ```
2.  Build and install the Rust library for development:
    ```bash
    cd rust_phoneme_tokenizer
    maturin develop
    ```

## Usage

Run the provided Python script to see the tokenizer in action:

```bash
python phoneme_tokenizer.py
```

## License

This project is licensed under the MIT License.
