# QuizScript

QuizScript is a small DSL we built for our Principles of Programming Languages course. You write multiple-choice questions in a `.qz` file, and it compiles them into printable HTML files (a test sheet and an answer key).

## Setup

You only need **Python 3.11+**. You don't need to install Java or ANTLR since the generated parser files are already committed in `quizscript/generated/`.

```bash
git clone [https://github.com/TuFarm/QuizScript.git](https://github.com/TuFarm/QuizScript.git)
cd QuizScript
pip install -r requirements.txt
```

## How to run

Basic usage:

```bash
python main.py examples/01_basic.qz -o out.html
```

This creates two files:
- `out.html` — the quiz without answers
- `out.key.html` — the same quiz with the correct options highlighted and an answer key at the bottom

If your quiz uses `random(...)`, pass `--seed` to get the same output every time:

```bash
python main.py examples/02_param.qz --seed 42 -o out.html
```

If you only want the test sheet without the answer key:

```bash
python main.py examples/01_basic.qz -o out.html --no-key
```

## Export to PDF

Open `out.html` (or `out.key.html`) in a browser like Chrome or Edge, hit `Ctrl + P`, and select **Save as PDF**. The stylesheet already has `@media print` rules (2cm margins, 12pt font, and `break-inside: avoid` so questions don't get cut in half across pages).

## Running tests

```bash
python -m pytest
```