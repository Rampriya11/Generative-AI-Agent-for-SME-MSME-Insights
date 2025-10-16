from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import OllamaLLM
from langchain.chains import RetrievalQA
import os

# Embeddings
embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

# Vectorstore path
persist_directory = os.path.join(os.path.dirname(__file__), '../chroma_db')

# Load vectorstore
vectorstore = Chroma(persist_directory=persist_directory, embedding_function=embeddings, collection_name='sme_data')
retriever = vectorstore.as_retriever()

# LLM
llm = OllamaLLM(model="llama3")

# RAG chain with reduced chain type for speed
qa_chain = RetrievalQA.from_chain_type(llm=llm, chain_type='stuff', retriever=retriever, return_source_documents=False)

def query_rag(question):
    return qa_chain.run(question)
