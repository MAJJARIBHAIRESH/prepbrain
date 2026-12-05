company: General
year: 2025
topic: rag
difficulty: easy
source: rag_video_notes.md
---
## What is chunking
Chunking splits documents into pieces small enough to embed and retrieve. Splitting by topic or question keeps each chunk self-contained, which usually retrieves better than a fixed token count.
[00:04:10]

## Embeddings and vector databases
An embedding maps text to a vector so that similar meanings are close together. Vector databases such as Chroma, Qdrant and Pinecone store the vectors and find nearest neighbours quickly. Metadata filters narrow the search before similarity ranking.
[00:09:45]

## Why RAG reduces hallucination
The model answers from retrieved source text instead of memory alone. Asking it to cite the chunk it used makes answers checkable.
[00:15:02]
