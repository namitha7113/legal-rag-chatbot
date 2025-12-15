import os
from PyPDF2 import PdfReader

DATA_DIR = "data"
documents = []

# Read files
for filename in os.listdir(DATA_DIR):
    file_path = os.path.join(DATA_DIR, filename)

    if filename.lower().endswith(".pdf"):
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
        documents.append(text)

    elif filename.lower().endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            documents.append(f.read())

# Chunking
chunks = []
CHUNK_SIZE = 400

for doc in documents:
    for i in range(0, len(doc), CHUNK_SIZE):
        chunks.append(doc[i:i + CHUNK_SIZE])

print(f"Loaded {len(documents)} documents")
print(f"Created {len(chunks)} text chunks")

# Save chunks
import pickle
with open("chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)
