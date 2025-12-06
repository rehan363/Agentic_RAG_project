from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings.base import Embeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from typing import List
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")
# Ensure the environment variable is set
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set.")

#load the file
with open('visionaimind_scrape.txt', 'r') as file:
    embeding_text = file.read()

#split the text into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
)
text = text_splitter.split_text(embeding_text)

print(f"Split text into {len(text)} chunks.")

embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001",google_api_key=gemini_api_key)
vectors = embeddings.embed_documents( text)
print(f"Generated {len(vectors)} embeddings.")
print(len(vectors[0]))

