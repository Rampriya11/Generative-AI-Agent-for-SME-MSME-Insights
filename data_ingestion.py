import pandas as pd
from sentence_transformers import SentenceTransformer
import chromadb
import os

# Load data
data_path = os.path.join(os.path.dirname(__file__), '../data/sme_data.csv')
df = pd.read_csv(data_path)

# Convert to documents
documents = []
for _, row in df.iterrows():
    doc = f"In {row['Month']}, Sales were {row['Sales (INR)']} INR, Expenses {row['Expenses (INR)']} INR, Customers {row['Customers']}, Inventory Cost {row['Inventory Cost (INR)']} INR, Marketing Spend {row['Marketing Spend (INR)']} INR."
    documents.append(doc)

# Embeddings
model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
embeddings = model.encode(documents)

# ChromaDB
client = chromadb.PersistentClient(path=os.path.join(os.path.dirname(__file__), '../chroma_db'))
collection = client.get_or_create_collection(name='sme_data')
for i, doc in enumerate(documents):
    collection.add(ids=[str(i)], documents=[doc], embeddings=[embeddings[i]])

print("Data ingested successfully.")
