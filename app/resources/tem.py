from langchain_ollama import OllamaLLM

from router import rl
from faq import ingest_faq_data,faq_chain
from pathlib import Path
from sql import sql_chain
import os
llm = OllamaLLM(model="llama3")

def ask(query):
    route_obj = rl(query)
    route = route_obj.name
    
    # route = rl(query).name
    print("Detected route:", route)

    if route == "faq":
        answer = faq_chain(query)
        return answer
    elif route == "sql":
        return  sql_chain(query)
    else:
        return f"Route {route} not implemented yet"


def main():
    print("E-commerce Chatbot (type 'exit' to quit)\n")
    faq_path = Path(__file__).parent / "faq_data.csv"
    ingest_faq_data(faq_path)
    
    # db_path = Path(__file__).parent / "flipkart_data.db"

    messages = []

    while True:
        query = input("You: ")

        if query.lower() == "exit":
            print("Goodbye!")
            break

        # store user message
        messages.append({"role": "user", "content": query})

        # get response
        response = ask(query)

        # print assistant response
        print("Bot:", response)

        # store bot response
        messages.append({"role": "assistant", "content": response})


if __name__ == "__main__":
    main()