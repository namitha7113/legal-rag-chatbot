
---

# 📄 `report.md` (1–2 Pages – Part B)

```md
# Legal Chatbot using RAG – Short Report

## 1. Introduction
The objective of this project is to design and implement a legal chatbot capable of answering domain-specific legal queries using a Retrieval-Augmented Generation (RAG) approach. The system retrieves relevant legal document excerpts and generates responses grounded strictly in the retrieved content, thereby minimizing hallucination and improving reliability.

---

## 2. Approach Overview
The system follows a classical RAG pipeline:
1. Legal documents are ingested from PDF and TXT files.
2. The documents are split into manageable text chunks.
3. Each chunk is vectorized using a Bag-of-Words representation.
4. User queries are vectorized using the same method.
5. Cosine similarity is used to retrieve the most relevant document chunks.
6. Responses are generated using the retrieved legal context.

This approach ensures transparency and traceability of answers.

---

## 3. Document Ingestion and Processing
Legal documents are loaded using a lightweight PDF reader and standard text file handling.  
To improve retrieval performance, documents are split into fixed-size chunks, allowing fine-grained matching between queries and legal content.

---

## 4. Retrieval Mechanism
Instead of relying on heavy deep-learning embeddings, the system uses a Bag-of-Words vectorization combined with cosine similarity.  
This approach:
- Is computationally efficient
- Works reliably on limited hardware
- Provides interpretable retrieval behavior

---

## 5. Observations
- The chatbot successfully retrieves relevant legal passages for common legal queries.
- Retrieval quality improves when documents are well-structured and focused.
- The system avoids hallucination by strictly using retrieved content.
- Query response time is fast due to lightweight computation.

---

## 6. Limitations
- The system does not generate paraphrased or abstractive answers.
- Retrieval accuracy depends on keyword overlap.
- No ranking refinement or semantic embeddings are used.

---

## 7. Potential Improvements
- Incorporating transformer-based embeddings for semantic similarity
- Adding LLM-based answer generation with citation support
- Introducing evaluation metrics for retrieval accuracy
- Deploying the system as a web or API-based service

---

## 8. Conclusion
This project demonstrates a complete and reliable Retrieval-Augmented Generation pipeline for legal question answering.  
By prioritizing grounded responses, system transparency, and reproducibility, the chatbot serves as a strong foundation for more advanced legal AI systems.
