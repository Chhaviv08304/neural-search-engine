Project Name: NeuralSearch

🚀 Overview NeuralSearch is a semantic search engine capable of understanding the intent and context behind a user's query, rather than just matching keywords. Unlike "Ctrl+F" which fails if exact words aren't present, NeuralSearch uses Artificial Intelligence to find relevant information based on meaning.

💡 The Problem it Solves Traditional search engines struggle with synonyms. If a user searches for "how to code", a standard algorithm might miss a document titled "Introduction to Programming" because the words don't match exactly. NeuralSearch solves this by mapping both the query and documents into a shared high-dimensional vector space.

⚙️ How it Works

Ingestion: The app accepts raw text data (notes, articles, or documentation).

Vectorization: It uses the all-MiniLM-L6-v2 Transformer model to convert text into 384-dimensional vector embeddings.

Retrieval: When a query is entered, the engine calculates the Cosine Similarity (angle) between the query vector and document vectors.

Ranking: Results are ranked by confidence score, allowing the system to surface the most semantically relevant answers.

🛠️ Tech Stack

Language: Python

AI Model: Sentence-Transformers (HuggingFace)

Math Backend: NumPy (Linear Algebra)

Frontend/Deployment: Streamlit Cloud
