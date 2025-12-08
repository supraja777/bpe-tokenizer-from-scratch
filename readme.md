# 🧠 Simple Byte Pair Encoding (BPE) from Scratch – Python

![alt text](image.png)

This repository contains a **pure Python implementation of Byte Pair Encoding (BPE)** – the same subword tokenization technique used by modern LLMs like GPT, BERT, and LLaMA.

No external libraries. No tokenizers.
Just raw logic — built completely from scratch to understand how LLM tokenization really works.

---

## 🔍 What is Byte Pair Encoding (BPE)?

Byte Pair Encoding is a **subword tokenization algorithm** that works by:

1. Starting from **character-level tokens**
2. Finding the most frequent **adjacent character pair**
3. Merging that pair into a **new token**
4. Repeating this process many times

This allows the tokenizer to learn:

* Common words (`the`, `and`, `ing`)
* Subwords (`ing`, `ed`, `ion`)
* Character patterns (`th`, `re`, `an`)

It is **essential for training LLMs** because:

* It drastically reduces vocabulary size
* It handles unknown words effectively
* It captures word structure accurately

flowchart TD
    A[Input Text File: the-verdict.txt] --> B[Split into Words & Characters]
    B --> C[Count Adjacent Character Pairs]
    C --> D{Max Merges Reached?}
    D -- No --> E[Find Most Frequent Pair]
    E --> F[Merge Pair Across Corpus]
    F --> C
    D -- Yes --> G[Build Final Vocabulary]
    G --> H[Token → ID Mapping]
    H --> I[Encode Input Text]
    I --> J[Token ID Sequence]
    J --> K[Decode Tokens]
    K --> L[Reconstructed Text Output]

---

## ⚙️ Features Implemented

✅ Train BPE on any text file
✅ Builds token vocabulary from learned merges
✅ Handles unknown tokens using `<unk>`
✅ Encode text → token IDs
✅ Decode token IDs → original text
✅ Fully customizable `num_merges`
✅ No libraries except `collections.Counter`

---

## 🧩 Code Overview

The main class:

```python
class SimpleBPE:
    def __init__(self, num_merges=300):
        self.num_merges = num_merges
        self.merges = []
        self.vocab = {}
        self.inverse_vocab = {}
```

### Key Methods

| Method              | Purpose                             |
| ------------------- | ----------------------------------- |
| `train(text)`       | Learns merges and builds vocabulary |
| `encode(text)`      | Converts text → token IDs           |
| `decode(token_ids)` | Converts token IDs → text           |
| `getVocab()`        | Returns vocabulary                  |
| `getMerges()`       | Returns learned merges              |

---

## 🚀 How to Run

1. Put your training text in **`the-verdict.txt`**
2. Run the script

```bash
python bpe.py
```

Example test in code:

```python
token_ids = bpe.encode("Implemented Byte pair encoding@#$!~`?")
print(token_ids)
print(bpe.decode(token_ids))
```

---

## 📌 Example Output

**Tokens (after merging):**

```
['Impl', 'ement', 'ed', ' ', 'By', 'te', ' ', 'pa', 'ir', ...]
```

**Token IDs:**

```
[120, 88, 243, 41, 91, 203, 41, 115, 98, ...]
```

**Decoded back:**

```
Implemented Byte pair encoding@#$!~`?
```

(Exact output will vary depending on training data and merges.)

---




