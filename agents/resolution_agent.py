import pandas as pd
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_community.llms import Ollama
from langchain.docstore.document import Document

# Load historical data
df = pd.read_csv('Historical_ticket_data.csv')

# Create documents
documents = []
for _, row in df.iterrows():
    text = f"Issue Category: {row['Issue Category']}\nSentiment: {row['Sentiment']}\nPriority: {row['Priority']}\nSolution: {row['Solution']}\nResolution Status: {row['Resolution Status']}"
    documents.append(Document(page_content=text, metadata={"ticket_id": row['Ticket ID']}))

# Embeddings
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Vector store
vectorstore = FAISS.from_documents(documents, embeddings)

# LLM
llm = Ollama(model="llama3")

# Retrieval QA
qa_chain = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=vectorstore.as_retriever())

def recommend_resolution(issue_description: str):
    """Recommend resolution based on historical data."""
    query = f"Find similar issues and solutions for: {issue_description}"
    result = qa_chain.invoke(query)
    return result["result"]
