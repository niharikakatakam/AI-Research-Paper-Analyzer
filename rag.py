from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def create_chunks(text, chunk_size=1000):
    words = text.split()

    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)

    return chunks


def find_relevant_chunks(question, chunks, top_k=3):
    vectorizer = TfidfVectorizer(stop_words="english")

    documents = chunks + [question]

    vectors = vectorizer.fit_transform(documents)

    similarities = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    )[0]

    top_indices = similarities.argsort()[-top_k:][::-1]

    return [chunks[i] for i in top_indices]