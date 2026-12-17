# Self-Hosted Multimodal RAG Pipeline

A self-hosted Retrieval-Augmented Generation (RAG) pipeline for processing company PDF documents containing text, tables, images, forms, captions, and technical content.

The pipeline uses **Docling** for document understanding, **BGE-M3** for dense and sparse embeddings, **Qdrant** for vector storage, and **Ollama** for local LLM and VLM inference.

---

## 1. Project Structure

```text
self-hosted-rag/
│
├── app/
│   ├── embeddings/
│   │   ├── __init__.py
│   │   └── bge_m3_embedding.py
│   │
│   ├── ingestion/
│   │   ├── extractors/
│   │   │   ├── form_extractor.py
│   │   │   ├── image_extractor.py
│   │   │   ├── table_extractor.py
│   │   │   ├── technical_content_extractor.py
│   │   │   └── text_extractor.py
│   │   │
│   │   ├── processing/
│   │   │   ├── form_processing.py
│   │   │   ├── image_description.py
│   │   │   ├── image_processing.py
│   │   │   ├── table_description.py
│   │   │   ├── table_processing.py
│   │   │   ├── technical_content_processing.py
│   │   │   └── text_processing.py
│   │   │
│   │   ├── __init__.py
│   │   ├── docling_loader.py
│   │   ├── document_processor.py
│   │   ├── label_classifier.py
│   │   ├── recursive_chunking.py
│   │   └── text_cleaner.py
│   │
│   ├── llm/
│   │   ├── __init__.py
│   │   └── local_llm.py
│   │
│   ├── retrieval/
│   │   ├── __init__.py
│   │   └── hybrid_retriever.py
│   │
│   ├── vectorstore/
│   │   ├── __init__.py
│   │   ├── collection_manager.py
│   │   ├── ingestion_storage.py
│   │   ├── qdrant_client.py
│   │   └── vector_storage.py
│   │
│   ├── __init__.py
│   ├── ingestion_pipeline.py
│   └── retrieval_pipeline.py
│
├── data/
├── docs/
├── models/
├── result_img/
├── tests/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

*Note: Keep the project structure consistent with the actual files in your repository. The `tests/` folder is intended for test scripts; add it if it does not already exist.*

### Folder and File Descriptions

**`app/embeddings/`**
- `bge_m3_embedding.py` – Generates dense and sparse embeddings using BGE-M3.

**`app/ingestion/extractors/`**
- `text_extractor.py` – Extracts text elements.
- `table_extractor.py` – Extracts tables, captions, bounding boxes, and page references.
- `image_extractor.py` – Extracts and saves images.
- `form_extractor.py` – Extracts form elements and field information.
- `technical_content_extractor.py` – Extracts formulas, code, and other technical content.

**`app/ingestion/processing/`**
- `text_processing.py` – Cleans and prepares extracted text.
- `table_processing.py` – Converts extracted tables into Markdown format and prepares captions.
- `table_description.py` – Generates textual table descriptions using the local LLM.
- `image_processing.py` – Prepares extracted images for VLM processing.
- `image_description.py` – Generates image descriptions using the local VLM.
- `form_processing.py` – Processes extracted form elements.
- `technical_content_processing.py` – Processes formulas, code, and technical content.

**Other ingestion modules**
- `docling_loader.py` – Loads PDF documents using Docling.
- `label_classifier.py` – Classifies document elements into different categories.
- `document_processor.py` – Coordinates extraction and processing.
- `text_cleaner.py` – Cleans extracted text.
- `recursive_chunking.py` – Splits processed content into smaller chunks.

**`app/llm/`**
- `local_llm.py` – Handles local LLM and VLM integration through Ollama.

**`app/retrieval/`**
- `hybrid_retriever.py` – Performs dense and sparse hybrid retrieval and combines results using RRF.

**`app/vectorstore/`**
- `qdrant_client.py` – Handles Qdrant connection.
- `collection_manager.py` – Creates and manages Qdrant collections.
- `ingestion_storage.py` – Stores embeddings and payloads during ingestion.
- `vector_storage.py` – Handles vector storage and retrieval operations.

**Main pipeline files**
- `ingestion_pipeline.py` – Executes the document ingestion workflow.
- `retrieval_pipeline.py` – Executes the retrieval and answer-generation workflow.

---

## 2. Project Setup

### Create a Virtual Environment

Open CMD or PowerShell in the project directory:

```bash
python -m venv venv
```

### Activate the Virtual Environment

**Windows CMD:**

```cmd
venv\Scripts\activate
```

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Qdrant Installation

Qdrant is used as the vector database to store and retrieve document embeddings and associated payload data.

**Official GitHub Releases:**

https://github.com/qdrant/qdrant/releases

### Installation Steps

1. Open the official GitHub Releases page.
2. Download the appropriate Windows release.
3. Extract the downloaded file if it is an archive.
4. Run `qdrant.exe`.
5. Qdrant will start locally.

**Default URLs:**

- REST API: `http://localhost:6333`
- gRPC: `localhost:6334`

---

## 4. Ollama Installation

Ollama is used to download and run local LLM and VLM models.

### Install Ollama

Open PowerShell and execute:

```powershell
irm https://ollama.com/install.ps1 | iex
```

### Download the LLM Model

```bash
ollama pull llama3.2:1b
```

### Download the VLM Model

```bash
ollama pull gemma3:4b
```

### Check Ollama Installation

```bash
ollama --version
```

### Check Downloaded Models

```bash
ollama list
```

Expected models:

```text
llama3.2:1b
gemma3:4b
```

### Simple Difference

- **Ollama:** Software used to manage and run local AI models.
- **Llama 3.2 1B:** Local LLM used for text generation and table descriptions.
- **Gemma 3 4B:** Local VLM used for image understanding and visual descriptions.
- **`ollama pull`:** Command used to download a model.

---

## 5. Configuration Setup

Whenever you process a new PDF document, update the configuration values in the `.env` file.

### A. Create the `.env` File

Open CMD in the project root directory:

```cmd
copy .env.example .env
```

This creates a `.env` file using the values from `.env.example`.

### B. Update the `.env` File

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
LLM_MODEL=llama3.2:1b
VLM_MODEL=gemma3:4b
```

### C. Configuration Details

| Variable | Description |
|---|---|
| `PDF_FILE` | Path to the input PDF document. |
| `CHUNKS_FILE` | Path where generated chunks are saved. |
| `COLLECTION_NAME_INGESTION` | Qdrant collection used by the ingestion pipeline. |
| `COLLECTION_NAME_RETRIEVAL` | Qdrant collection used by the retrieval pipeline. |
| `QDRANT_URL` | URL of the running Qdrant server. |
| `EMBEDDING_MODEL_PATH` | Local directory containing the BGE-M3 model. |
| `OLLAMA_URL` | URL of the local Ollama server. |
| `LLM_MODEL` | Ollama model used for text generation. |
| `VLM_MODEL` | Ollama model used for image understanding and descriptions. |

**Important:**
- Update the configuration when processing a different document or using a different collection.
- Keep `.env` in the project root directory.
- Do not commit the actual `.env` file to GitHub.
- Add `.env` to `.gitignore` and share only `.env.example`.

---

## 6. Windows Hugging Face Symlink Permission Issue

### Issue

While running the ingestion pipeline, Docling or another component may download model files from Hugging Face.

During model downloading, you may encounter a symbolic link (symlink) permission error on Windows.

This can happen because Hugging Face uses symbolic links in its model cache, and Windows may restrict their creation when the required permissions are unavailable.

### Recommended Solution: Enable Windows Developer Mode

1. Open Windows Settings.
2. Navigate to **System → For developers**.
3. Enable **Developer Mode**.
4. Restart CMD or VS Code.
5. Activate the Python virtual environment.
6. Run the ingestion pipeline again.

### Alternative Solution: Run as Administrator

If you cannot enable Developer Mode:

1. Close VS Code.
2. Open VS Code using **Run as administrator**.
3. Activate the Python virtual environment.
4. Run the ingestion pipeline again.

**Note:** This issue is related to Windows symbolic link permissions during model downloading. It is not necessarily an error in the RAG pipeline code.

---

## 7. Multimodal RAG Ingestion Pipeline

The ingestion pipeline processes different types of content separately and combines the processed information before chunking and embedding generation.

### Step 1: Document Loading

- Loads the input PDF using Docling.
- Converts the PDF into a Docling Document.
- Preserves document structure and element information.

### Step 2: Label Classification

The label classifier identifies and categorizes document elements into:

- Text
- Forms
- Technical content
- Tables
- Captions
- Images

### Step 3: Text Extraction and Processing

1. Text Extractor extracts text elements.
2. Text Processing cleans and prepares the extracted text.
3. Processed text is sent to document assembly.

### Step 4: Form Extraction and Processing

1. Form Extractor identifies form elements and fields.
2. Form Processing prepares the extracted field information.
3. Processed form content is sent to document assembly.

### Step 5: Technical Content Extraction and Processing

1. Technical Content Extractor identifies formulas, code, and other technical elements.
2. Technical Content Processing prepares the extracted content.
3. Processed technical content is sent to document assembly.

### Step 6: Table Extraction and Processing

The table workflow has two processing paths.

**Path A: Text-Based Table Description**

1. Table Extractor extracts table content.
2. Table Processing converts the table into Markdown format and associates its caption.
3. The local LLM generates a natural-language table description.
4. The generated table description is prepared for document assembly.

**Path B: Visual Table Description**

1. The table extractor identifies the table bounding box and page reference.
2. The corresponding PDF page is rendered.
3. The table region is cropped from the rendered page.
4. The associated caption is included as context.
5. The local VLM analyses the cropped table image.
6. The VLM generates a visual table description in text format.
7. The visual table description is prepared for document assembly.

This provides both the original structured table content and a visual interpretation of the table.

### Step 7: Caption Association

1. Captions are extracted from the document.
2. Captions are associated with their corresponding tables or images.
3. The associated captions are passed to the relevant processing workflow.

### Step 8: Image Extraction and Processing

1. Image Extractor extracts and saves images from the PDF.
2. Image Processing prepares the extracted images for VLM analysis.
3. The associated caption is included as context where available.
4. The local VLM analyses the image.
5. The VLM generates an image description in text format.
6. The image description is prepared for document assembly.

### Step 9: Document Assembly

- Combines processed text.
- Combines processed forms.
- Combines technical content.
- Combines original table content and generated table descriptions.
- Combines visual table descriptions.
- Combines image descriptions and associated captions.
- Retains relevant source information and metadata.

### Step 10: Recursive Chunking

- Splits the assembled document content into smaller chunks.
- Applies the configured chunk size and overlap.
- Preserves relevant metadata such as source, page number, and content type where available.

### Step 11: BGE-M3 Embedding Generation

BGE-M3 generates:

- Dense embeddings.
- Sparse embeddings.

The embeddings are generated from the processed textual content, including text extracted from documents and descriptions generated for tables and images.

### Step 12: Qdrant Vector Storage

- Stores dense vectors.
- Stores sparse vectors.
- Stores payload information such as text, source, page number, and content type.
- Stores image file paths or references in payloads when required.

**Note:** Extracted image files are stored separately. Qdrant stores their references and associated textual information, not the raw image files.

---

## 8. Multimodal RAG Retrieval Pipeline

The retrieval pipeline finds relevant document chunks and generates an answer using the local LLM.

### Step 1: User Query

Accepts the user's question.

### Step 2: Query Processing

Processes the input query before embedding generation.

### Step 3: BGE-M3 Query Embedding

Generates dense and sparse query representations using BGE-M3.

### Step 4: Hybrid Retrieval

Performs two types of search:

- Dense vector search.
- Sparse vector search.

### Step 5: Reciprocal Rank Fusion (RRF)

Combines and ranks the results from dense and sparse searches.

### Step 6: Retrieve Relevant Chunks

Retrieves the most relevant document chunks from Qdrant.

### Step 7: Local LLM Integration

Sends the retrieved context and user question to the local LLM through Ollama.

### Step 8: Generate Context-Based Answer

The local LLM generates an answer using the retrieved document content.

### Step 9: Response to User

Returns the generated answer.

---

## 9. Project Execution Order

Follow this order when running the project:

1. Create and activate the Python virtual environment.
2. Install the required Python dependencies.
3. Install and start the Qdrant server.
4. Install Ollama and download the required LLM and VLM models.
5. Create the `.env` file from `.env.example`.
6. Update the PDF path, collection names, and model configurations.
7. Ensure the BGE-M3 model is available locally.
8. Run the ingestion pipeline.
9. Extract and classify the document elements.
10. Process text, forms, technical content, tables, captions, and images.
11. Generate table and image descriptions using the local LLM and VLM.
12. Assemble the processed content and generate recursive chunks.
13. Generate dense and sparse embeddings using BGE-M3.
14. Store vectors and metadata in Qdrant.
15. Run the retrieval pipeline.
16. Test document retrieval and context-based answer generation.

---

## 10. Multimodal RAG Pipeline Architecture

The following diagram represents the document ingestion and retrieval workflows.

```mermaid
flowchart TD
    A[Company Documents PDF] --> B[Docling Loader]
    B --> C[Docling Document]
    C --> D[Label Classifier]

    D --> T[Text]
    D --> F[Forms]
    D --> TC[Technical Content]
    D --> TB[Tables]
    D --> CP[Captions]
    D --> IM[Images]

    T --> TE[Text Extractor]
    TE --> TP[Text Processing]

    F --> FE[Form Extractor]
    FE --> FP[Form Processing]

    TC --> TCE[Technical Content Extractor]
    TCE --> TCP[Technical Content Processing]

    TB --> TBE[Table Extractor]
    TBE --> TPR[Table Processing - Markdown + Caption]
    TPR --> LLM1[Local LLM]
    LLM1 --> TD[Table Description - Text]


    CP --> CA[Associate Caption with Image or Table]
    CA --> TPR
  
    CA --> IP

    IM --> IE[Image Extractor]
    IE --> IP[Image Processing]
    IP --> VLM2[Local VLM]
    VLM2 --> ID[Image Description - Text]

    TP --> DA[Document Assembly]
    FP --> DA
    TCP --> DA
    TD --> DA
    ID --> DA

    DA --> RC[Recursive Chunking]
    RC --> EMB[BGE-M3 Embeddings - Dense + Sparse]
    EMB --> QD[Qdrant Vector Database]
    QD --> STORE[Store Vectors + Metadata]

    UQ[User Query] --> QP[Query Processing]
    QP --> QE[BGE-M3 Query Embedding]
    QE --> HR[Hybrid Retrieval]
    STORE --> HR

    HR --> DS[Dense Search + Sparse Search]
    DS --> RRF[Reciprocal Rank Fusion - RRF]
    RRF --> RR[Retrieve Relevant Chunks]
    RR --> LLM2[Local LLM - Ollama]
    LLM2 --> ANS[Generate Context-Based Answer]
    ANS --> RESP[Response to User]
```

---

## 11. Technologies Used

| Component | Technology |
|---|---|
| Document Understanding | Docling |
| PDF Processing and Page Rendering | PyMuPDF |
| Text Chunking | LangChain RecursiveCharacterTextSplitter |
| Embedding Model | BGE-M3 |
| Vector Database | Qdrant |
| Local LLM | Ollama - Llama 3.2 1B |
| Local VLM | Ollama - Gemma 3 4B |
| Table Description Generation | Local LLM |
| Visual Table Description | Local VLM |
| Image Description Generation | Local VLM |
| Dense Retrieval | Dense Vector Search |
| Sparse Retrieval | Sparse Vector Search |
| Result Ranking | Reciprocal Rank Fusion (RRF) |
| Programming Language | Python |

---

## 12. Important Notes

- This project uses a self-hosted RAG architecture.
- Document processing, embedding generation, and inference use locally configured models and services.
- Docling is used to understand and extract structured document content.
- PyMuPDF is used for PDF-level operations such as rendering pages and cropping table regions, where required.
- BGE-M3 supports dense and sparse embedding generation.
- Qdrant stores vectors along with document text and metadata in payloads.
- Extracted image files are stored separately; their paths can be referenced in Qdrant payloads.
- Original table content should be preserved alongside LLM-generated and VLM-generated descriptions.
- Image descriptions are generated using a local VLM.
- Scanned PDFs may require OCR, depending on the document and extraction configuration.
- Extraction quality should be validated for complex tables, charts, diagrams, and scanned documents.
- Keep `.env` private and commit only `.env.example` to GitHub.
