
"""
File: embeddings.py

Description
-----------
Demonstrates text embeddings using Google Gemini in LangChain.

Embeddings convert text into dense numerical vectors that capture
semantic meaning. Similar texts produce similar vectors, making
embeddings the foundation of Retrieval-Augmented Generation (RAG).
"""

from pathlib import Path
import sys

# -------------------------------------------------------------------
# Add the project root to the module search path.
# -------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from utils.helpers import print_separator, print_title

# Load environment variables from .env
load_dotenv()


def main() -> None:
    """Demonstrates Gemini text embeddings."""

    print_title("Gemini Text Embeddings")

    # Initialize Gemini embedding model
    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001"
    )
    text = "LangChain makes it easy to build applications powered by LLMs."

    # Generate embedding vector
    vector = embeddings.embed_query(text)

    print("Input Text:\n")
    print(text)

    print_separator()

    print(f"Embedding Dimension : {len(vector)}")

    print_separator()

    print("First 10 Vector Values:\n")
    print(vector[:10])


if __name__ == "__main__":
    main()


# =============================================================================
# Concept Summary
#
# Gemini converts input text into numerical embedding vectors.
#
# gemini-embedding-001 produces 3072 dimensions by default.
#
# These vectors can be stored in vector databases and used for
# semantic search and Retrieval-Augmented Generation (RAG).
# =============================================================================
