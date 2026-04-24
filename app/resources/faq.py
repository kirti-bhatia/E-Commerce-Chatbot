import pandas as pd
from pathlib import Path
import chromadb
from chromadb.utils import embedding_functions  
from langchain_community.llms import Ollama


llm = Ollama(model="llama3")
# faq_path =Path(__file__).parent / "C:\\Users\\Kirti Bhatia\\PycharmProjects\\ecommerce chatbot\\app\\resources\\faq_data.csv"

faq_path = Path(__file__).parent / "faq_data.csv"

chroma_client = chromadb.Client()
collection_name ="faq_data"
ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name='sentence-transformers/all-MiniLM-L6-v2')

def ingest_faq_data(path):
    if collection_name not in [c.name for c in chroma_client.list_collections()]:
        collection = chroma_client.get_or_create_collection(
            name=collection_name,
            embedding_function=ef
        )
        df = pd.read_csv(path)
        docs =df['question'].to_list()
        metadata = [{'answer': ans} for ans in df['answer'].to_list()]
        ids = [f"id_{i}" for i in range(len(docs))]
        collection.add(
            documents=docs,
            metadatas=metadata,
            ids=ids )
        print(f"Ingested {len(docs)} FAQ entries into collection '{collection_name}'.")
    else:
        print(f"Collection '{collection_name}' already exists. Skipping ingestion.")


def get_relevant_qa(query):
    collection = chroma_client.get_collection(name=collection_name)
    result = collection.query(
        query_texts=[query],
        n_results=2
    )
    return result


def generate_answer(query, context):
    prompt = f"""You are a helpful ecommerce assistant.

Answer the user's question in a clear, friendly, and human-like way using ONLY the information provided.

- Keep the tone natural and conversational
- Do not repeat the context word-for-word
- Make the answer sound like a real assistant
- If answer is not in context, say "I don't know"


    Context:
    {context}

    Question:
    {query}
    """

    return llm.invoke(prompt)


def faq_chain(query):
    result = get_relevant_qa(query)
    # context ="".join([r.get('answer') for r in result["metadatas"][0]])
    context = result["metadatas"][0][0]["answer"]
    
    # context = "\n".join(
    # [item["answer"] for item in result["metadatas"][0]])
    # print("Context: ", context)
    answer = generate_answer(query,context)
    return answer


if __name__ == "__main__":
    # print(Path(__file__).parent)
    ingest_faq_data(faq_path)
    query = "How can I track my order?"
    result = get_relevant_qa(query)
    print(result["metadatas"][0][0]["answer"])
   