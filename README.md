# rag-pipeline

## Self-Hosted RAG Pipeline

## 1. Project Setup

### Create a Virtual Environment

Open CMD in the project directory and run:

```cmd
python -m venv venv
```

### Activate the Virtual Environment

For Windows CMD:

```cmd
venv\Scripts\activate
```

### Install Dependencies

Add the required Python libraries to `requirements.txt`.

Install all dependencies:

```cmd
pip install -r requirements.txt
```

---

## 2. Qdrant Installation

Qdrant is used as the vector database to store and retrieve document embeddings.

**Official GitHub Releases:**

https://github.com/qdrant/qdrant/releases

### Installation Steps

1. Open the official GitHub Releases page.
2. Download the appropriate Windows release file.
3. Extract the downloaded file if it is an archive.
4. Run the Qdrant executable (`qdrant.exe`).
5. Qdrant will start running locally on your computer.

**Default URLs:**

- REST API: `http://localhost:6333`
- gRPC: `localhost:6334`

---

## 3. Ollama Installation

Ollama is used to download and run local Large Language Models (LLMs).

### Install Ollama

Open PowerShell and execute:

```powershell
irm https://ollama.com/install.ps1 | iex
```

### Download the LLM Model

Open CMD or Terminal and run:

```cmd
ollama pull llama3.2:1b
```

This command downloads the Llama 3.2 1B model from the Ollama model registry to your computer.

### Check Ollama Installation

```cmd
ollama --version
```

### Check Downloaded Models

```cmd
ollama list
```

Expected model:

```text
llama3.2:1b
```

### Simple Difference

- **Ollama:** Software used to manage and run local LLM models.
- **Llama 3.2:** AI model downloaded using Ollama.
- **ollama pull:** Command used to download a model.

---

## 4. Changing the Input Document and Collection Name

Whenever you want to process a new PDF document, update the configuration values in the `.env` file.

### A. Create `.env` File

The project contains a `.env.example` file with the required configuration variables.

Open CMD in your project root directory and run:

```cmd
copy .env.example .env
```

This creates a `.env` file with all the values from `.env.example`.

**Note:** If `.env` already exists, CMD will ask whether you want to overwrite it.

### B. Update `.env` File

```env
# Input PDF file
PDF_FILE=

# Chunks file
CHUNKS_FILE=

# Qdrant collection names
COLLECTION_NAME_INGESTION=
COLLECTION_NAME_RETRIEVAL=

# Qdrant Configuration
QDRANT_URL=http://localhost:6333

# Embedding Model
EMBEDDING_MODEL_PATH=models/bge-m3

# Ollama Configuration
OLLAMA_URL=http://localhost:11434
LLM_MODEL=
```

### C. Important Notes

- **PDF_FILE:** Specify the input PDF document file name.
- **CHUNKS_FILE:** Specify where the processed chunks will be saved (TXT file).
- **COLLECTION_NAME_INGESTION:** Qdrant collection name used by the ingestion pipeline.
- **COLLECTION_NAME_RETRIEVAL:** Qdrant collection name used by the retrieval pipeline.
- Update these values whenever you want to process a different document or use a different collection.
- Keep the `.env` file in the project root directory.
- Do not share your actual `.env` file publicly. Add it to `.gitignore` and share only `.env.example`.

---

## 5. Run the RAG Pipeline

Make sure the virtual environment is activated and Qdrant is running.

### Step 1: Run the Ingestion Pipeline

```cmd
python -m app.ingestion_pipeline
```

This pipeline performs:

- Document loading
- Text cleaning
- Recursive chunking
- BGE-M3 embedding generation
- Dense and sparse vector storage in Qdrant

### Step 2: Run the Retrieval Pipeline

```cmd
python -m app.retrieval_pipeline
```

This pipeline performs:

- User question processing
- Query embedding generation
- Dense and sparse hybrid retrieval
- Reciprocal Rank Fusion (RRF)
- Local LLM integration
- Final answer generation

---

## 6. Project Execution Order

1. Activate the Python virtual environment.
2. Start the Qdrant server.
3. Ensure Ollama is installed and the required model is downloaded.
4. Create the `.env` file from `.env.example`.
5. Update the `.env` configuration values.
6. Run the ingestion pipeline.
7. Run the retrieval pipeline.
8. Test document retrieval and answer generation.

---

## 7. Project Architecture

```text
Documents
    |
    v
Ingestion Pipeline
    |
    v
Document Loading
    |
    v
Text Cleaning
    |
    v
Recursive Chunking
    |
    v
BGE-M3 Embeddings
    |
    v
Qdrant Vector Database
    |
    v
Retrieval Pipeline
    |
    v
Hybrid Search + RRF
    |
    v
Local LLM (Ollama)
    |
    v
Final Answer
```
vlm:
ollama pull gemma3:4b