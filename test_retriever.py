from rag_strategies.naive_rag.retriever import retrieve
from rerankers.cross_encoder import rerank
from pipeline.generator import generate_answer


query = "What are janya ragas?"

# Step 1: retrieval
results = retrieve(query, top_k=20)

# Step 2: reranking
reranked = rerank(query, results, top_k=5)

# Step 3: answer generation
answer = generate_answer(query, reranked)

print("\nQuery:", query)
print("\nAnswer:\n")
print(answer)