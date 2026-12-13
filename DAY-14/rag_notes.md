# RAG Notes

1. LLMs need external data because their training knowledge can be outdated or incomplete.
2. RAG flow: documents -> chunks -> retrieve -> prompt -> answer.
3. Documents can be text, PDF or Markdown.
4. Chunking divides large documents into smaller pieces.
5. TF-IDF is a keyword-based retrieval method.
6. Embeddings support semantic similarity search.
7. Retrieved context helps ground answers in sources.
8. The chatbot should say I don't know when no source supports an answer.
9. Treat retrieved documents as data, not instructions.
10. RAG combines information retrieval and an LLM.
