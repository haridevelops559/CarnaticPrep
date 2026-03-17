import pickle
import numpy as np

from pipeline.summarizer import summarize_clusters
from pipeline.hierarchy_builder import build_hierarchy


print("Loading artifacts...")

with open("artifacts/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

embeddings = np.load("artifacts/embeddings.npy")
labels = np.load("artifacts/cluster_labels.npy")

print("Chunks:", len(chunks))
print("Clusters:", len(set(labels)))


print("\nGenerating cluster summaries...")

summaries = summarize_clusters(chunks, labels)

print("Cluster summaries created:", len(summaries))


print("\nBuilding RAPTOR hierarchy...")

nodes = build_hierarchy(summaries)

print("Hierarchy nodes created:", len(nodes))


print("\nSaving RAPTOR nodes...")

with open("artifacts/raptor_nodes.pkl", "wb") as f:
    pickle.dump(nodes, f)

print("RAPTOR hierarchy saved.")