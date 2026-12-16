# Quantum Science RAG Chatbot

A beginner-friendly Retrieval-Augmented Generation (RAG) chatbot that helps users understand quantum science and quantum computing through simple, context-based explanations.

The chatbot retrieves relevant information from selected research papers and uses a Large Language Model (LLM) to generate understandable answers grounded in the retrieved documents.

## 1. Project Overview

Understanding quantum science can be challenging for beginners because research papers often contain complex terminology and mathematical concepts.

This project provides a conversational interface where users can ask questions about quantum science and receive beginner-friendly explanations based on a curated knowledge base.

### Key Features

- PDF document ingestion and text extraction.
- Text chunking for efficient document retrieval.
- Semantic embedding generation.
- Vector storage and similarity-based retrieval.
- Context-aware answer generation using an LLM.
- Source information and citations.
- Interactive user interface through `ui.py`.
- RAG evaluation using RAGAS.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| LLM | Groq API – GPT-OSS-20B |
| Embedding model | Sentence Transformers – all-MiniLM-L6-v2 |
| Vector database | Weaviate Cloud |
| Vector indexing | HNSW |
| Similarity metric | Cosine similarity |
| RAG framework | LangChain |
| Evaluation | RAGAS |
| User interface | `ui.py` |

## 3. System Architecture

The application follows a Retrieval-Augmented Generation architecture with two main workflows: document ingestion and question answering.

### Architecture Diagram

```mermaid
flowchart TD
    A[Research Papers - PDF] --> B[Document Loader]
    B --> C[Text Splitter]
    C --> D[Embedding Model]
    D --> E[Weaviate Vector Database]

    F[User Question] --> G[ui.py - User Interface]
    G --> H[Embedding Model]
    H --> I[RAG Retriever]
    E --> I
    I --> J[Relevant Context]
    J --> K[Groq LLM - GPT-OSS-20B]
    K --> L[Generated Answer]
    L --> G
```

### Workflow Explanation

**Document Ingestion**

1. Research papers are loaded from PDF files.
2. Extracted text is divided into smaller chunks.
3. The embedding model converts chunks into numerical vectors.
4. Vectors and associated metadata are stored in Weaviate Cloud.

**Question Answering**

1. The user submits a question through the interface.
2. The question is converted into an embedding.
3. The retriever searches Weaviate for relevant chunks.
4. Retrieved context is passed to the LLM.
5. Groq generates an answer using the retrieved information.
6. The answer and source information are displayed through `ui.py`.

## 4. Project Setup

### Prerequisites

- Python 3.14.7
- Git
- Weaviate Cloud account
- Groq API key

### Clone the Repository

```bash
git clone https://github.com/shiv-1024/Quantum-Science-RAG-Chatbot.git
cd Quantum-Science-RAG-Chatbot
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## 5. Environment Configuration

Create a `.env` file in the project root directory.

Add the following configuration:

```env
GROQ_API_KEY=your_groq_api_key
WEAVIATE_URL=your_weaviate_cluster_url
WEAVIATE_API_KEY=your_weaviate_api_key
```

Replace the placeholder values with your actual credentials.

**Security:** Never upload your `.env` file or expose API keys in the GitHub repository.

## 6. Running the Application

After installing dependencies and configuring the environment variables:

1. Ensure your Weaviate Cloud database is accessible.
2. Confirm that the required collection and document vectors are available.
3. Start the chatbot using the UI entry point:

```bash
python ui.py
```

Follow the local URL or launch instructions displayed in the terminal to access the application.

## 7. RAG Evaluation

The chatbot is evaluated using RAGAS to assess the quality of its generated responses.

The evaluation dataset contains user questions, retrieved contexts, generated responses, and reference answers.

### Evaluation Metrics

| Metric | Purpose |
|---|---|
| Faithfulness | Measures whether generated claims are supported by retrieved context. |
| Answer Relevancy | Measures how relevant the generated answer is to the user's question.
