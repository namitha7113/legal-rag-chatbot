import pickle
import math
from collections import Counter


def build_word_vector(text):
    """
    Converts input text into a word-frequency vector
    """
    tokens = text.lower().split()
    return Counter(tokens)


def compute_cosine_score(vec_a, vec_b):
    """
    Calculates cosine similarity between two vectors
    """
    common_words = set(vec_a) & set(vec_b)

    dot_product = sum(vec_a[word] * vec_b[word] for word in common_words)

    magnitude_a = math.sqrt(sum(value ** 2 for value in vec_a.values()))
    magnitude_b = math.sqrt(sum(value ** 2 for value in vec_b.values()))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


# Load stored vectors and text chunks
with open("vectors.pkl", "rb") as vector_file:
    stored_vectors = pickle.load(vector_file)

with open("chunks.pkl", "rb") as chunk_file:
    document_chunks = pickle.load(chunk_file)


def respond_to_query(user_input, results_count=3):
    """
    Finds and displays the most relevant document chunks
    """
    input_vector = build_word_vector(user_input)

    similarity_scores = []
    for index, stored_vector in enumerate(stored_vectors):
        score = compute_cosine_score(input_vector, stored_vector)
        similarity_scores.append((score, index))

    similarity_scores.sort(key=lambda x: x[0], reverse=True)

    print("\n🔍 Relevant Legal Extracts:\n")
    for score, idx in similarity_scores[:results_count]:
        print(document_chunks[idx][:300], "\n")

    print("📌 Final Note:")
    print("The response is derived strictly from the retrieved legal text.")


# Interactive loop
while True:
    user_question = input("\nEnter a legal question (type 'exit' to quit): ")

    if user_question.strip().lower() == "exit":
        print("Session ended.")
        break

    respond_to_query(user_question)
