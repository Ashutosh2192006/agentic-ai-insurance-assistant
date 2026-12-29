# AI Insurance Assistant

An AI-powered insurance assistant built with Python, Ollama, Semantic Kernel, and Streamlit.

The application uses specialized agents to answer policy questions, perform insurance calculations, and check coverage information using policy documents.

> **Note:** This is a software demonstration project. Its included sample insurance policy is fictional and does not represent a real insurance product.

## Features

- Policy question answering using insurance documents.
- Retrieval-Augmented Generation (RAG) with keyword-based retrieval.
- Basic rule-based coverage checking.
- Premium and discount calculations.
- Remaining sum insured calculations.
- Semantic Kernel plugin integration.
- Multi-agent architecture with a Coordinator Agent.
- Interactive Streamlit chat interface.
- Automated unit and integration tests.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Ollama | Local language model runtime |
| Llama 3.2 | Language model |
| Semantic Kernel | AI orchestration and plugins |
| Streamlit | Web interface |
| unittest | Automated testing |

## Architecture

```text
User
 |
 v
Streamlit UI
 |
 v
Coordinator Agent
 |
 +----------------+----------------+
 |                |                |
 v                v                v
Policy Agent   Calculation Agent  Coverage Agent
 |                |                |
 v                v                v
Policy RAG     Calculator       Coverage Checker
 |                |                |
 v                v                v
Policy         Semantic          Policy
Documents      Kernel            Documents
 |
 v
Ollama - Llama 3.2
ai-insurance-assistant/
|
+-- app/
|   +-- agents/
|   +-- core/
|   +-- plugins/
|   +-- rag/
|   +-- services/
|   +-- main.py
|   +-- ui.py
|
+-- data/
|   +-- sample_policies/
|
+-- docs/
+-- scripts/
+-- tests/
+-- requirements.txt
+-- README.md
+-- .gitignore

## Requirements

- Python 3.12
- Ollama
- Llama 3.2 model
- Dependencies listed in requirements.txt

## Installation

1. Clone the repository:

   git clone <YOUR_GITHUB_REPOSITORY_URL>

2. Navigate to the project:

   cd ai-insurance-assistant

3. Create and activate a virtual environment:

   py -3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1

4. Install dependencies:

   python -m pip install -r requirements.txt

5. Ensure Ollama is running and the model is available:

   ollama pull llama3.2

## Run the Application

Start the Streamlit interface:

    python -m streamlit run app/ui.py

Alternatively, run the command-line interface:

    python -m app.main

## Run Tests

Run automated unit tests:

    python -m unittest discover -s tests -v

Run plugin integration tests:

    python -m tests.test_plugin_execution

Run AI calculation tests:

    python -m tests.test_ai_calculations

## Sample Questions

- What is the sum insured under the sample policy?
- Is dental treatment covered?
- Calculate the total premium if the base premium is 12000 and additional charges are 2000.
- Calculate the premium after a 10% discount on 14000.
- What is the remaining sum insured after a claim of 100000 from 500000?

## Current Limitations

- Retrieval currently uses keyword matching rather than vector embeddings.
- Coverage classification uses basic rule-based matching.
- Agent routing currently uses keyword-based rules.
- The included policy document is fictional.
- Responses should not be treated as financial, legal, or insurance advice.

## Future Improvements

- Semantic vector search and embedding-based retrieval.
- More robust policy clause and exclusion analysis.
- Improved agent routing.
- Source-level citations and document references.
- Support for additional policy document formats.
- Expanded testing and interface improvements.

## Disclaimer

This project is intended for educational and software demonstration purposes only. It does not provide actual insurance coverage, determine real claim eligibility, or replace professional insurance advice.
