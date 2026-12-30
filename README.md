# AI Expense Categorizer

An AI-powered expense categorization system built using Generative AI, Google Gemini, LangChain, and structured LLM outputs. It analyzes natural-language expense descriptions and classifies them into predefined categories and spending types.

## Project Overview

The AI Expense Categorizer helps users understand and organize their expenses by entering simple text descriptions. It generates structured JSON responses containing the expense category, expense type, and a confidence note.

## Features

- **AI-powered classification:** Uses Google Gemini to categorize expenses.
- **Structured outputs:** Uses Pydantic models to generate consistent JSON responses.
- **Input and output guardrails:** Validates user input and model output.
- **Redis caching:** Stores previous results to reduce repeated LLM calls.
- **Langfuse observability:** Tracks LLM interactions and application traces.
- **Gradio interface:** Provides a simple interactive web application.
- **Evaluation:** Includes a test dataset covering 11 expense categories.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM | Google Gemini |
| LLM Framework | LangChain |
| Structured Output | Pydantic |
| User Interface | Gradio |
| Caching | Redis |
| Observability | Langfuse |
| Testing | Pytest |

## Expense Categories

The application supports:

- Food & Groceries
- Transportation
- Utilities
- Healthcare
- Education
- Entertainment
- Shopping
- Housing
- Travel
- Personal Care
- Other

Expense types:

- Essential
- Non-Essential
- Unclear

## Example

**Input:**
```text
Paid monthly electricity bill
```

**Output:**
```json
{
  "expense_category": "Utilities",
  "expense_type": "Essential",
  "confidence_note": "The description clearly indicates a household utility payment."
}
```

## Project Structure

```text
LLM_Project_Phase1/
│
├── app.py
├── config.py
├── schemas.py
├── expense_engine.py
├── guardrails.py
├── cache.py
├── langfuse_config.py
├── evaluation.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── prompts/
│
└── tests/
    └── test_cases.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sricharanadontula/Expense_Categorizer.git
cd Expense_Categorizer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a template.

Add your own credentials:

- GOOGLE_API_KEY
- REDIS_HOST
- REDIS_PORT
- REDIS_USERNAME
- REDIS_PASSWORD
- LANGFUSE_SECRET_KEY
- LANGFUSE_PUBLIC_KEY
- LANGFUSE_BASE_URL

Never upload your actual `.env` file or API credentials to GitHub.

### 5. Run the application

```bash
python app.py
```

Open the local Gradio URL displayed in the terminal.

## Evaluation Results

The application was evaluated using 25 test cases across the supported expense categories.

| Metric | Result |
|---|---:|
| Category Accuracy | 100% |
| Expense Type Accuracy | 100% |
| Overall Accuracy | 100% |
| Correct Predictions | 25/25 |

*Note: These results represent performance on the project's 25-example evaluation dataset.*

## Future Improvements

- Expand the evaluation dataset.
- Add expense history and analytics.
- Support CSV expense uploads.
- Build personalized spending insights.
- Deploy the application for public access.

## Author

**Sri Charana Dontula**

GitHub: https://github.com/sricharanadontula

