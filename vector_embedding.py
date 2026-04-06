import json
import joblib
import numpy as np
from sentence_transformers import SentenceTransformer

# Load chunks JSON
with open("hr_policy_chunks.json", "r", encoding="utf-8") as f:
    data = json.load(f)

chunks = data["chunks"]

# Model for embedding
model = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")

# Extract only text content
texts = [chunk["content"] for chunk in chunks]

# Create embeddings
print("Generating embeddings...")
embeddings = model.encode(texts, show_progress_bar=True)

# Convert to numpy array to ensure compatibility
embeddings = np.array(embeddings)

# Save everything
joblib.dump({
    "chunks": chunks,
    "embeddings": embeddings
}, "embedding.joblib")

print("Saved embeddings to embedding.joblib")
print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
