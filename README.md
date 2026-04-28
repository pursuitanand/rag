pip install -r requirements.txt
The following environment is selected: c:\Workspaces\cursor\rag-demo\.venv\Scripts\python.exe
.venv\Scripts\activate
pip install openai faiss-cpu numpy
pip install python-dotenv
$env:OPENAI_API_KEY="your-api-key-here"
python main.py

pipeline.py → prepares data
embedder.py → converts text → vectors
vector_store.py → retrieves relevant chunks
main.py → orchestrates everything (including final answer)

Stage	                Implementation
Layout Identification	identify_layout()
Data Extraction	        extract_data()
Semantic Chunking	    semantic_chunking()
Enrich Chunks	        enrich_chunks()
Generate Embeddings	    generate_embeddings()
Load Vectors	        VectorStore.add()

If you want to make this more “real-world”:

🔹 Replace Layout Detection
PDFs → pymupdf
HTML → BeautifulSoup
🔹 Better Chunking
Use token-aware splitting (tiktoken)
Or semantic splitters (LangChain / LlamaIndex)
🔹 Enrichment Ideas
Add:
keywords
summaries
document titles
section headers