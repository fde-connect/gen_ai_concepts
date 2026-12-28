# Embeddings Learning Notebooks

Five beginner-friendly Jupyter notebooks covering the embedding syllabus.

## Files
1. `01_embedding_fundamentals.ipynb` – concepts, tokens, vectors, dimensions, semantic meaning.
2. `02_embedding_models_and_python.ipynb` – embedding model types, Hugging Face, LangChain, query/document embeddings.
3. `03_vector_math_similarity_search.ipynb` – dot product, Euclidean distance, cosine similarity, top-K and threshold.
4. `04_advanced_embeddings.ipynb` – contextual embeddings, transformers, pooling, normalization, dense/sparse/hybrid, multilingual and multimodal.
5. `05_embeddings_in_rag_without_vector_db.ipynb` – chunking, embedding chunks, in-memory retrieval, and optional Groq LLM handoff.

## Setup
Python 3.10+ recommended. Open the notebooks in Jupyter Notebook, JupyterLab, or Google Colab.

Most practical cells install their own packages with `%pip`. The Hugging Face sentence-transformer model downloads on first use and requires internet access.

Optional Groq example in notebook 5 requires `GROQ_API_KEY` to be configured in the environment.

**No vector database is used in these notebooks.** The similarity search examples use Python memory and NumPy only.
