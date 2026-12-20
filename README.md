# AI Expense Intelligence

A Python-based AI expense management backend that converts natural language expense descriptions into structured, validated financial records using a local large language model.

## Features

- Natural language expense extraction using Ollama.
- Structured JSON outputs with Pydantic validation.
- Original amount verification to detect incorrect AI-generated amounts.
- Fixed expense categories for consistent classification.
- Bounded retries, timeouts and exception handling.
- Manual review before saving AI-extracted expenses.
- Expense creation, retrieval, deletion and filtering.
- SQL-based spending calculations and category aggregation.
- Automated API and expense validation tests.
- Evaluation of extraction accuracy and prompt improvements.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| FastAPI | REST API |
| SQLite | Persistent expense storage |
| Pydantic | Data validation and structured outputs |
| Ollama – Llama 3.2 1B | Local LLM inference |
| Requests | HTTP communication with Ollama |
| Pytest | Automated testing |
| Git and GitHub | Version control |

## Architecture

```text
User enters an expense description
                |
                v
          FastAPI endpoint
                |
                v
     Original amount extraction
                |
                v
          Ollama local LLM
                |
                v
           JSON parsing
                |
                v
        Pydantic validation
                |
                v
         Amount verification
                |
                v
           User review
                |
                v
          SQLite database
```

AI extraction and database insertion are handled separately, allowing users to review and correct extracted information before saving.

## Example

Input:

```text
I spent $25 on pizza.
```

Expected structured output:

```json
{
  "item": "pizza",
  "amount": 25.0,
  "category": "food"
}
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /health | Application health check |
| POST | /expenses/extract | Extract expense details using AI |
| POST | /expenses | Save a reviewed expense |
| GET | /expenses | Retrieve and filter expenses |
| GET | /expenses/total | Calculate total spending |
| GET | /expenses/{expense_id} | Retrieve a specific expense |
| DELETE | /expenses/{expense_id} | Delete an expense |

Expenses can also be filtered using category and minimum amount query parameters.

## Evaluation Results

The extraction pipeline was evaluated using 40 synthetic expense descriptions with expected items, amounts and categories.

| Metric | Baseline | Improved Prompt | Final Version |
|---|---:|---:|---:|
| Item accuracy | 40% | 97.5% | 97.5% |
| Amount accuracy | 100% | 100% | 100% |
| Category accuracy | 60% | 62.5% | 75% |
| Overall exact-match accuracy | 22.5% | 62.5% | 72.5% |

Overall exact-match accuracy improved by 50 percentage points, from 9/40 to 29/40 fully correct examples, following:

- Few-shot prompting.
- More explicit extraction instructions.
- Reduced model temperature.
- Consistent expense category definitions.

An example is considered fully correct only when the extracted item, amount and category all match the expected values.

All three evaluations used the same synthetic dataset. These results demonstrate iterative improvements on the evaluation examples and are not an independent measure of performance on unseen data.

## Reliability Measures

- Pydantic validation for required fields and positive amounts.
- Verification of extracted amounts against the original input.
- Structured JSON schemas to guide model responses.
- Maximum of three extraction attempts.
- HTTP request timeouts and exception handling.
- Rejection of missing, non-positive or ambiguous multiple-number inputs.
- Manual confirmation before expense persistence.

## Automated Testing

The project has passed 11 automated API and expense validation tests, covering:

- Health endpoint.
- Valid expense creation.
- Invalid expense rejection.
- Missing expense handling.
- Successful AI extraction using mocked responses.
- AI extraction failure handling.
- Empty input rejection.
- Zero and negative amount validation.

Mocking is used to test API behaviour independently of the local language model.

Run the tests:

```bash
python -m pytest -v
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/builtbyakshara/AI-Expense-Intelligence.git
cd AI-Expense-Intelligence
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows CMD:

```cmd
.venv\Scripts\activate.bat
```

Activate on macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Set up Ollama

Install Ollama from https://ollama.com and download the model:

```bash
ollama pull llama3.2:1b
```

Start the Ollama server if it is not already running:

```bash
ollama serve
```

### 5. Start the FastAPI application

In a separate terminal with the virtual environment activated:

```bash
python database.py
python -m uvicorn main:app --reload
```

### 6. Access API documentation

Open Swagger UI:

http://127.0.0.1:8000/docs

### 7. Run the evaluation

With Ollama running:

```bash
python evaluate.py
```

## Limitations

- The lightweight local language model may produce incorrect item names and expense categories.
- The extraction pipeline currently supports simple, single-amount expense descriptions.
- Exact-match evaluation may penalize semantically equivalent item descriptions.
- The evaluation dataset is relatively small and synthetic.
- SQLite monetary values use floating-point storage rather than a production-grade decimal representation.
- The application is a single-user backend without authentication.
- AI-generated information requires user review before persistence.

## Project Status

Completed as a learning-focused AI engineering backend demonstrating LLM integration, structured outputs, data validation, REST APIs, persistent storage, automated testing and iterative evaluation.

## Author

Lakshmi Akshara

GitHub: https://github.com/builtbyakshara