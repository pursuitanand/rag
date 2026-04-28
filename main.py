from config import OPENAI_API_KEY
from pipeline import identify_layout, extract_data, semantic_chunking, enrich_chunks
from embedder import generate_embeddings
from vector_store import VectorStore


#client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
print("API Key Loaded:", OPENAI_API_KEY is not None)
# Load document
with open("sample_docs/sample.txt") as f:
    text = f.read()

# Pipeline
layout = identify_layout(text)
data = extract_data(layout)
chunks = semantic_chunking(data)
enriched_chunks = enrich_chunks(chunks)

texts = [c["text"] for c in enriched_chunks]

# Generate embeddings
embeddings = generate_embeddings(texts)

# Load vectors
dim = len(embeddings[0])
store = VectorStore(dim)
store.add(embeddings, texts)

# Query
query = "What is machine learning?"
query_embedding = generate_embeddings([query])[0]

results = store.search(query_embedding)

print("\n🔍 Query:", query)
print("\n📄 Retrieved Chunks:")
for r in results:
    print("-", r)

# ADD THIS PART (RAG generation step)
context = "\n".join(results)

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": "Answer using only the provided context."},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {query}"}
    ]
)

print("\nFinal Answer:")
print(response.choices[0].message.content)