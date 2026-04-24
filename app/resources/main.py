import os
from websockets import route
os.environ["STREAMLIT_WATCHER_TYPE"] = "none"

import streamlit as st 
from router import rl
from faq import ingest_faq_data,faq_chain
from pathlib import Path
from sql import sql_chain


# faq_path = os.path.join("app", "resources", "faq_data.csv")

faq_path = Path(__file__).parent / "faq_data.csv"

# faq_path = Path(__file__).parent / "app/resources/faqstreamlit _data.csv"
# ingest_faq_data(faq_path)
if "faq_loaded" not in st.session_state:
    ingest_faq_data(faq_path)
    st.session_state["faq_loaded"] = True
# db_path = Path(__file__).parent / "flipkart_data.db"

# print("DB PATH:", db_path)

# print("DB PATH:", db_path)
# print("EXISTS:", db_path.exists())
# query = "suggest me top 3 nike shoes under 5000?"
# route_obj = rl(query)
# print("ROUTE OBJ:", route_obj)
# print("USER QUERY:", query)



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




st.title("E commerce chatbot")
query = st.chat_input("write your query")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

if query:
    with st.chat_message("user"):
        st.markdown(query)
    st.session_state.messages.append({"role":"user", "content":query})

    response = str(ask(query))
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role":"assistant","content":response})
   

