from pathlib import Path
import numpy as np
from FlagEmbedding import BGEM3FlagModel

BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "models" / "bge-m3"

# Load BGE-M3 model
model = BGEM3FlagModel(
    str(MODEL_PATH),
    use_fp16=False
)
def generate_embeddings(chunks):

    # Generate embeddings
    output = model.encode(
        chunks,
        batch_size=4,
        max_length=8192,
        return_dense=True,
        return_sparse=True,
        return_colbert_vecs=False
    )

    # Extract dense and sparse embeddings
    dense_embeddings = output["dense_vecs"]
    sparse_embeddings = output["lexical_weights"]

    
    return dense_embeddings, sparse_embeddings
    






















