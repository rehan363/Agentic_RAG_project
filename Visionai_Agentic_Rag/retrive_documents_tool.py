import os
from google import generativeai as genai
from pinecone import Pinecone
from langchain_google_genai import GoogleGenerativeAIEmbeddings

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index_name = "visionai"
index = pc.Index(index_name)

gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set.")

def retrieve_documents(query: str, top_k: int = 5) ->list:
    """
    Retrieve documents from Pinecone index based on a query.

    Args:
        query (str): The search query.
        top_k (int): The number of top results to return.

    Returns:
        list: A list of retrieved documents with their metadata.
    """
    # Generate embeddings for the query
    embeddings = GoogleGenerativeAIEmbeddings(model='models/embedding-001', google_api_key=gemini_api_key)
    querry_embedding = embeddings.embed_query([query][0])

    result = index.query(
        vector=querry_embedding,
        top_k=top_k,
        include_metadata=True,
        namespace="visionai"
    )

    return [result.metadata ["text"] for result in result.matches]
