# N-Gram Novel Generator

A polite, lightweight Python tool that builds Bigram and Trigram language models from public-domain novels and generates short passages in a matching style.

## Table of Contents

- [Summary](#summary)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Technical Overview](#technical-overview)
- [Limitations](#limitations)
- [License & Data](#license--data)

## Summary

This script trains simple N-gram models on plain `.txt` novels (for example, Project Gutenberg texts) and generates 50-word continuations given a seed. It is intended for experimentation and learning rather than production use.

## Features

- Bigram and Trigram modeling
- Laplace (add-one) smoothing to avoid zero probabilities
- Weighted random sampling for next-word selection
- Works with local `.txt` files (offline)

## Requirements

- Python 3.7 or newer
- `requests` (optional — used when fetching texts directly from web mirrors)

## Installation

1. Clone or download the repository.
2. (Optional) Install dependencies:

```bash
pip install requests
```

3. Place Project Gutenberg `.txt` files in the same folder as the script, or allow the script to fetch them if internet access is available.

## Usage

Run the script from the project folder:

```bash
python ghostwriter.py
```

Follow the prompts:
- Select a novel (or provide a path/URL)
- Provide seed words:
	- Bigram: one seed word
	- Trigram: two seed words

The script prints generated 50-word passages for each model to the console.

## Technical Overview

The models estimate conditional probabilities from observed counts. For a Bigram model:

$$
P(w_n\mid w_{n-1})=\frac{\mathrm{count}(w_{n-1},w_n)+1}{\mathrm{count}(w_{n-1})+V}
$$

where $V$ is the vocabulary size and the +1 implements Laplace smoothing.

Trigram probabilities are estimated similarly using pairs as context.

## Limitations

- Context window is short: 1 word (Bigram) or 2 words (Trigram).
- The script limits input to the first ~200,000 characters of a text to keep memory and processing time reasonable.
- Output quality is limited by the model's simplicity and the training text.

## License & Data

This project is intended for educational use. Source novels should be public-domain works (e.g., Project Gutenberg). When reusing texts, respect Project Gutenberg terms and include attribution where appropriate.

If you would like, I can add a short example output block or create a `requirements.txt` and a permissive `LICENSE` file. Let me know which you'd prefer.