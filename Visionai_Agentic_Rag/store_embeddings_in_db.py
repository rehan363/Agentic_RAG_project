# store the generated embeddings in Pinecone database
import pinecone
from pinecone import Pinecone, ServerlessSpec
from dotenv import load_dotenv
import os
from generate_embedings import vectors, text
load_dotenv()
pinecone_api_key = os.getenv("PINECONE_API_KEY")
# Ensure the environment variable is set
if not pinecone_api_key:
    raise ValueError("PINECONE_API_KEY environment variable is not set.")
# Initialize Pinecone

pc = Pinecone(api_key = pinecone_api_key)

# Connect to index
index_name = "visionai"
index = pc.Index(index_name)
print(f"Connected to index: {index_name}")

#prepare data for pinecone
data = []
for i, (chunck, vectors) in enumerate(zip(text, vectors)):
    data.append({
        "id": f"doc_{i}",
        "values": vectors,
        "metadata": {"text": chunck}
    })


index.upsert(vectors=data, namespace="visionai")


#verify storage

stats = index.describe_index_stats()
print("embeddings stored successfully.")
print(stats)