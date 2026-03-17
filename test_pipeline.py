import os
import pickle
import numpy as np

from pipeline.loader import load_pdf_json, load_csv_json
from pipeline.chunker import chunk_documents
from pipeline.raptor_tree import build_embeddings, cluster_embeddings


# ---------------------------------------------------
# Ensure artifacts folder exists
# ---------------------------------------------------

os.makedirs("artifacts", exist_ok=True)


# ---------------------------------------------------
# Load corpus
# ---------------------------------------------------

print("\nLoading corpora...")

pdf_docs = load_pdf_json("data/pdf_corpus (2).json")
csv_docs = load_csv_json("data/carnatic_csv_corpus.json")

documents = pdf_docs + csv_docs

print("PDF docs:", len(pdf_docs))
print("CSV docs:", len(csv_docs))
print("Total docs:", len(documents))


# ---------------------------------------------------
# CHUNKING
# ---------------------------------------------------

chunks_path = "artifacts/chunks.pkl"

if os.path.exists(chunks_path):

    print("\nLoading chunks from artifacts...")
    with open(chunks_path, "rb") as f:
        chunks = pickle.load(f)

else:

    print("\nCreating chunks...")
    chunks = chunk_documents(documents)

    with open(chunks_path, "wb") as f:
        pickle.dump(chunks, f)

    print("Chunks saved to artifacts/")

print("Chunks:", len(chunks))

print("\nExample chunk:\n")
print(chunks[0].page_content[:400])


# ---------------------------------------------------
# EMBEDDINGS
# ---------------------------------------------------

embeddings_path = "artifacts/embeddings.npy"

if os.path.exists(embeddings_path):

    print("\nLoading embeddings from artifacts...")
    embeddings = np.load(embeddings_path)

else:

    print("\nComputing embeddings (this may take time)...")
    embeddings = build_embeddings(chunks)

    np.save(embeddings_path, embeddings)

    print("Embeddings saved to artifacts/")

print("Embedding matrix shape:", embeddings.shape)


# ---------------------------------------------------
# CLUSTERING
# ---------------------------------------------------

clusters_path = "artifacts/cluster_labels.npy"

if os.path.exists(clusters_path):

    print("\nLoading cluster labels from artifacts...")
    labels = np.load(clusters_path)

else:

    print("\nClustering embeddings...")
    labels, model = cluster_embeddings(embeddings)

    np.save(clusters_path, labels)

    print("Cluster labels saved to artifacts/")

print("Clusters created:", len(set(labels)))




