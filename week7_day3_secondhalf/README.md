# Week 7 - Day 3: RAG Citations and Hallucination Reduction

This project implements the tasks in `Week7_Day3_SecondHalf(1).pdf`:
- Format retrieved chunks with source filename and page.
- Ask the model to cite facts inline and validate citations against retrieved chunks.
- Return an answer plus a sources list and flag fake citations.
- Compare three prompt versions on 10 questions (7 answerable, 3 unanswerable).
- Measure a low-score fallback.
- Include an optional second-LLM verification hook.

## Setup (Windows PowerShell)

```powershell
cd "C:\YOHO\TRAINING\Retrieval-Augmented Generation\week7-day3-secondhalf"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

No API key is needed for the offline demo and tests.

## Run the project

```powershell
python -m src.task1_citations
python -m src.task2_hallucinations
pytest -q
```

## Optional Groq connection

Copy `.env.example` to `.env`, add your Groq API key and an available model name.
Then run:

```powershell
python -m src.live_demo
```

Keep `.env` private; it is excluded by `.gitignore`.

## Project structure

```text
week7-day3-secondhalf/
├── data/
│   └── leave_policy.txt
├── src/
│   ├── __init__.py
│   ├── citations.py
│   ├── prompts.py
│   ├── evaluation.py
│   ├── task1_citations.py
│   ├── task2_hallucinations.py
│   └── live_demo.py
├── tests/
│   ├── test_citations.py
│   └── test_evaluation.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

The offline evaluation uses deterministic sample answers so the project runs without an LLM.
The hallucination counts are illustrative manual-review results for this small demonstration,
not a claim about general model performance.
