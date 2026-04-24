# from faq import ingest_faq_data, get_relevant_qa, faq_path
# from langchain_community.llms import Ollama

# llm = Ollama(model="llama3")

# if __name__ == "__main__":     
#     ingest_faq_data(faq_path)

#     query = "How can I track my order?"
#     result = get_relevant_qa(query)

#     context = result['documents'][0][0]
#     answer = result['metadatas'][0][0]['answer']

    
   

#     response = llm.invoke(f"""
#     You are an ecommerce assistant.

#     Question: {query}
#     Context: {context}
#     Answer: {answer}

#     Give a helpful and natural response.
#     """)

#     print(response)