from semantic_router import Route
from semantic_router.routers import SemanticRouter
import os
from pathlib import Path
from semantic_router.encoders import HuggingFaceEncoder
import pandas as pd

encoder = HuggingFaceEncoder(
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
)

# faq_path =Path(__file__).parent / "C:\\Users\\Kirti Bhatia\\PycharmProjects\\ecommerce chatbot\\app\\resources\\faq_data.csv"
faq_path = Path(__file__).parent / "faq_data.csv"


df = pd.read_csv(faq_path)
faq_utterances = df["question"].tolist()
faq = Route(
    name = "faq",
    utterances= faq_utterances+ [
        "track my order",
        "order tracking",
        "where is my order",
        "order status",
        "track delivery",
        "check my order status",
        "how to track order",
    ],
     score_threshold=0.3
)


sql = Route(
    name = "sql",
    utterances=[
        "I want to buy nike shoes that have 50% discount?",
        "Are tther any shoes under Rs. 3000?",
        "Do uh have a formal shoes in size 6?",
        "Are there any puma shoes on sale?",
        "what is the price of running puma shoes?"
    ],
     score_threshold=0.3
     )


routes = [faq,sql]
# router = RouteLayer(routes = [faq,sql],encoder = encoder )
rl = SemanticRouter(encoder=encoder, routes=routes, auto_sync="local", )

if __name__ =="__main__":
    result = rl("how can I track my order?")
    print(result.name)
    # print(result.score)
    print(rl("how can I track my order?").name)
    print(rl("Pink puma shoes under 5000").name)
    print(rl("Pink puma shoes on  50% discount").name)