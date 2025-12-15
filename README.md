Legal Chatbot using Retrieval-Augmented Generation (RAG)
Project Overview

This project is a simple legal question-answering chatbot built using a Retrieval-Augmented Generation (RAG) approach.
Instead of generating random answers, the chatbot searches legal documents first and responds only using the relevant content found in them.

The main goal is to provide reliable, transparent, and grounded answers to legal queries.

Problem Statement

Legal documents such as acts and judgments are usually long and difficult to search manually.
Finding specific information takes time and effort.

This project solves that by:

Retrieving relevant legal text from documents

Answering questions strictly based on retrieved content

Avoiding incorrect or hallucinated responses

How It Works

Legal documents (PDF/TXT) are loaded and split into small text chunks

Text is converted into vectors using Bag-of-Words

User questions are vectorized in the same way

Cosine similarity is used to find the most relevant chunks

Answers are generated only from the matched legal text

This ensures all responses are traceable and document-based.

Technologies Used

Python

PyPDF2 (PDF reading)

Bag-of-Words vectorization

Cosine similarity

Command-line interface

(No heavy ML or deep learning models are used.)

How to run:
pip install PyPDF2
python ingest.py
python embed_store.py
python chatbot.py
