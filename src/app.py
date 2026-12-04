from data_loader import load_all_documents
from embedding import EmbeddingPipeline
from pprint import pprint
from vecorstore import FaissVectorStore

def query(query:str):
    result=store.query(query_text=query)
    print(f"Query= {query} found data at distance {result[0].get('distance')}")

## Sample usage

if __name__ == '__main__':
    #docs = load_all_documents("C:/Users/ajayd/OneDrive/Documents/Antigravity/LangChainProject/ragtutorial/resources")
    
    store=FaissVectorStore("faiss_store")
    #store.build_from_documents(docs)
    store.load()
    query("What is agentic AI?")
    query("How does RAG work?")
    query("How do agents use tools?")
    query("What is machine learning?")
    query("How does python work?")
    query("sleep?")
    query("How to cook biriyani?")
    query("How to grow tomatoes?")

    # print(len(docs))
    # print(len(chunks))
    # print(embeddings[0])
    # print(len(embeddings[0]))
    #print(embeddings)