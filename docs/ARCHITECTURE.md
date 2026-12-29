# System Architecture – AI Insurance Assistant

## 1. Project Overview

The AI Insurance Assistant is a Python-based application that helps users interact with insurance policy documents, perform insurance calculations, and check policy coverage information.

The application combines a local Large Language Model (LLM), Retrieval-Augmented Generation (RAG), Semantic Kernel plugins, and a multi-agent architecture.

## 2. High-Level Architecture

```text
                    USER
                      |
                      v
                STREAMLIT UI
                      |
                      v
               COORDINATOR AGENT
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
      POLICY      CALCULATION   COVERAGE
      AGENT         AGENT        AGENT
          |           |           |
          v           v           v
      POLICY RAG   CALCULATOR   COVERAGE
          |        PLUGIN       CHECKER
          |           |           |
          v           v           v
      RETRIEVER   SEMANTIC      POLICY
          |       KERNEL        DOCUMENTS
          v           |
      POLICY          v
      DOCUMENTS      OLLAMA
                     LLAMA 3.2

After PowerShell returns to its normal prompt, run:

```powershell
Get-Content .\docs\ARCHITECTURE.md -TotalCount 15

## 3. Main Components

### Streamlit User Interface
Provides the chat interface through which users submit insurance-related questions and view responses.

### Coordinator Agent
Routes incoming questions to the appropriate specialized agent using keyword-based rules.

### Policy Agent
Retrieves relevant information from available insurance policy documents.

### Calculation Agent
Uses the Semantic Kernel insurance calculator plugin to perform mathematical calculations.

### Coverage Agent
Checks whether requested treatment information is explicitly mentioned in the policy documents.

## 4. Retrieval-Augmented Generation (RAG)

The RAG pipeline consists of:

1. Loading policy documents from the sample policy directory.
2. Splitting documents into smaller overlapping chunks.
3. Assigning source metadata and chunk identifiers.
4. Retrieving relevant chunks using keyword matching.
5. Supplying retrieved context to the local language model.
6. Generating answers grounded in the retrieved policy information.

The current retriever uses keyword overlap rather than vector embeddings.

## 5. Insurance Calculator Plugin

The calculator plugin provides three functions:

- calculate_total_premium
- calculate_discounted_premium
- calculate_remaining_sum_insured

Input validation prevents negative amounts and invalid discount percentages.

## 6. AI Integration

Semantic Kernel connects the application to the locally running Ollama service.

The application uses the Llama 3.2 model for language generation and automatic calculator function invocation.

## 7. Multi-Agent Workflow

The coordinator selects one of three agents:

- Policy Agent
- Calculation Agent
- Coverage Agent

Each agent handles a specialized category of insurance questions.

## 8. Data Flow

1. User enters a question in Streamlit.
2. The coordinator analyses the question.
3. The appropriate agent is selected.
4. The agent invokes the relevant service.
5. The service retrieves policy information or performs calculations.
6. The result is returned to the interface.
7. Streamlit displays the response and selected agent.

## 9. Technology Stack

- Python 3.12
- Streamlit
- Semantic Kernel
- Ollama
- Llama 3.2
- Regular expressions
- Python unittest framework

## 10. Testing Strategy

The project includes automated tests for:

- Coverage checking
- Policy information retrieval
- Calculator input validation
- Coordinator routing
- Plugin execution
- AI-driven calculator function calling

The automated unit test suite currently contains 20 tests.

## 11. Current Limitations

- Policy information comes from fictional sample documents.
- Retrieval currently uses keyword matching.
- Agent routing uses predefined keywords.
- Coverage checking uses basic text-matching rules.
- The application does not connect to real insurance providers.
- Responses are demonstrations and must not be treated as official insurance decisions.

## 12. Future Enhancements

- Integrate vector-based semantic search.
- Add document upload support.
- Improve coverage detection and policy interpretation.
- Introduce more advanced agent coordination.
- Add user authentication and conversation management.
- Expand automated testing and evaluation.

## Disclaimer

This project is an educational software demonstration. Its sample insurance policy is fictional. It does not provide actual insurance coverage, financial advice, or official claim decisions.

