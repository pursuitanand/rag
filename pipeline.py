import re
from typing import List, Dict

# 1. Layout Identification
def identify_layout(text: str) -> Dict:
    # Simple heuristic: detect paragraphs
    paragraphs = text.split("\n\n")
    return {"type": "text", "sections": paragraphs}

# 2. Data Extraction
def extract_data(layout: Dict) -> List[str]:
    return [sec.strip() for sec in layout["sections"] if sec.strip()]

# 3. Semantic Chunking
def semantic_chunking(texts: List[str], max_len: int = 150) -> List[str]:
    chunks = []
    for text in texts:
        sentences = re.split(r'(?<=[.!?]) +', text)
        chunk = ""
        for sent in sentences:
            if len(chunk) + len(sent) < max_len:
                chunk += " " + sent
            else:
                chunks.append(chunk.strip())
                chunk = sent
        if chunk:
            chunks.append(chunk.strip())
    return chunks

# 4. Enrich Chunks
def enrich_chunks(chunks: List[str]) -> List[Dict]:
    enriched = []
    for i, chunk in enumerate(chunks):
        enriched.append({
            "id": i,
            "text": chunk,
            "metadata": {
                "length": len(chunk),
                "source": "sample_doc"
            }
        })
    return enriched