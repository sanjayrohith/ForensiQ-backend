from sentence_transformers import SentenceTransformer
import pdfplumber
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def analyze_linguistic(file_path):
    try:
        texts = []

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    texts.append(text)

        if len(texts) < 2:
            return neutral()

        embeddings = model.encode(texts)
        similarities = []

        for i in range(len(embeddings) - 1):
            sim = cosine(embeddings[i], embeddings[i+1])
            similarities.append(sim)

        min_sim = min(similarities)
        risk = 0.0
        flags = []

        if min_sim < 0.6:
            risk = 0.7
            flags.append("Significant writing style deviation detected")

        return {
            "module": "linguistic",
            "risk_score": risk,
            "flags": flags,
            "details": {
                "min_similarity": float(min_sim)
            }
        }
    except:
        return neutral()

def cosine(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def neutral():
    return {
        "module": "linguistic",
        "risk_score": 0.0,
        "flags": [],
        "details": {}
    }
