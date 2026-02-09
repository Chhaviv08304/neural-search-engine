import numpy as np
from sentence_transformers import SentenceTransformer

class SearchEngine:
    def __init__(self):
        # Load the AI model (Small & Fast)
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.documents = []
        self.embeddings = None

    def index(self, docs):
        """Converts text list into a Matrix of numbers (Vectors)"""
        self.documents = docs
        self.embeddings = self.model.encode(self.documents)

    def search(self, query, top_k=3):
        """Finds the most similar vectors to the query"""
        if not self.documents:
            return []
            
        # 1. Convert Query to Vector
        query_vec = self.model.encode([query])[0]
        
        # 2. Math: Calculate Cosine Similarity
        # (How close is the query arrow to the document arrows?)
        scores = np.dot(self.embeddings, query_vec) / (
            np.linalg.norm(self.embeddings, axis=1) * np.linalg.norm(query_vec)
        )
        
        # 3. Sort results (Best to Worst)
        top_indices = np.argsort(scores)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            results.append({
                "text": self.documents[idx],
                "score": float(scores[idx])
            })
        return results