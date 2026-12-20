# AI Expense Intelligence

A Python-based AI expense management backend that converts natural language expense descriptions into structured, validated financial records.

## Features

- Natural language expense extraction using a local LLM
- Structured JSON outputs with Pydantic validation
- Original amount verification to prevent incorrect AI-generated amounts
- Bounded retries, timeouts and exception handling
- Manual review before saving extracted expenses
- Expense creation, retrieval, deletion and filtering
- SQL-based spending calculations and category aggregation
- Automated API and validation tests

## Technology Stack

- Python
- FastAPI
- SQLite
- Pydantic
- Ollama (Llama 3.2 1B)
- Requests
- Pytest
- Git and GitHub

## Architecture

User input → FastAPI → Ollama → JSON parsing → Pydantic validation → Amount verification → User review → SQLite

## Evaluation Results

Evaluated on 40 synthetic expense descriptions.

| Metric | Baseline | Improved |
|---|---:|---:|
| Item accuracy | 40% | 97.5% |
| Amount accuracy | 100% | 100% |
| Category accuracy | 60% | 62.5% |
| Overall exact-match accuracy | 22.5% | 62.5% |

Overall exact-match accuracy improved by 40 percentage points after introducing few-shot prompting and reducing model temperature.

Both evaluations used the same dataset. These results are not an independent measure of performance on unseen data.

## Automated Testing

11 automated API and expense validation tests passed.

```bash
python -m pytest -v
```

## Getting Started

Install the Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Install Ollama and download the local model:

```bash
ollama pull llama3.2:1b
```

Start Ollama:

```bash
ollama serve
```

Start the FastAPI application in another terminal:

```bash
python -m uvicorn main:app --reload
```

Open Swagger API documentation:

http://127.0.0.1:8000/docs

Run the extraction evaluation:

```bash
python evaluate.py
```

## Limitations

- The small local LLM may produce incorrect item classifications.
- Category accuracy requires further improvement.
- Input extraction currently supports simple, single-amount expense descriptions.
- Exact-match evaluation may penalize equivalent item descriptions.
- The application currently supports a single-user backend without authentication.

AI-generated expenses should be reviewed before saving.