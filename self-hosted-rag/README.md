venv:
python -m venv venv
venv\Scripts\activate
requirements.txt 
pip install -r requirements.txt 






refer:
document loader:
https://chatgpt.com/s/t_6b165efb50b4819182c573d890b789bb
cleans extracted text from PDF:
https://chatgpt.com/s/t_6b165ea5cef08191969caed7fc2deb5a

Remember:
- python app/text.py → Directly executes a Python file.
- python -m app.text → Executes a Python module through its package.


Recursive Chunking mean:
In simple words: Recursive chunking breaks large text into smaller pieces step by step, using different separators until each chunk fits the required size.
https://chatgpt.com/s/t_6b167f53308c8191b2e11dc79f49e6c5

Important parameters
Parameter	Meaning
chunk_size=100	Maximum target size of each chunk (in characters by default).
chunk_overlap=20	Number of characters shared between consecutive chunks.
https://chatgpt.com/s/t_6b168299d0fc819195b49ee4a53b1ae2
separators=["\n\n", "\n", " ", ""]
https://chatgpt.com/s/t_6b168bcecce081918fbb2a166147257e


for cleaned_file in cleaned_folder.glob("*.txt"):
https://chatgpt.com/s/t_6b16881b5ec48191a3ae6e0698daf887

BGE-M3 is provided by BAAI (Beijing Academy of Artificial Intelligence).
BGE-M3 working flow: 
https://chatgpt.com/s/t_6b169d8d9e84819193ece465be763c94

batch_size=4,
        max_length=8192,
how thay are linked
https://chatgpt.com/s/t_6b16a10126308191bc014fd83d697925
o/p show me
https://chatgpt.com/s/t_6b16a1130c948191b0e1c26445079a1d

It is processing the embeddings, not downloading the model.
https://chatgpt.com/s/t_6b16a877e83c819183567a03d86178da

model downloding concept:
https://chatgpt.com/s/t_6b16a8cf16e08191a5dd45afbc7ee6a8



folder structure:
https://chatgpt.com/s/t_6b168d0fd4cc819186e2ebc7228ab954

qdrant github official:https://github.com/qdrant/qdrant/releases?utm_source=chatgpt.com
windows 4 file to download.

Verify Qdrant API
Keep the PowerShell window running. Open these URLs in your browser:
1. Qdrant Server Status – should display the Qdrant version and status.
2. Qdrant Collections – should display an empty collections list.
Qdrant Server Status
http://localhost:6333/
Qdrant Collections
http://localhost:6333/collections

Verify your Qdrant server
Server running
Qdrant 1.20.3

- REST API: http://localhost:6333
- gRPC API: localhost:6334
- Dashboard: http://localhost:6333/dashboard

table and collection means same:
https://chatgpt.com/s/t_6b178c401e7c81919bc0d496f06ea5dc


qdrant/qdrant-web-ui:
https://github.com/qdrant/qdrant-web-ui?utm_source=chatgpt.com


# qdrant-client what it will do
qdrant-client is a Python library that allows your Python application to communicate with the Qdrant database server.
Think of it this way:
- Qdrant: Stores and manages your vectors, document chunks and metadata.
- qdrant-client: Acts as a bridge between your Python code and the Qdrant server.
https://chatgpt.com/s/t_6b179101ebd48191ae98b54703bc7595


# `QdrantClient`   can create local qdrant db:
https://chatgpt.com/s/t_6b1794e7797c8191ba175602fc81bf03

# QdrantCliet from this using qdrant db format is followed:
https://chatgpt.com/s/t_6b179603cd348191be55d144d25d1258        