import os

from tavily import TavilyClient
from dotenv import load_dotenv

from rag.retriever import (
    store_chunks
)

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


def search_topic(topic):

    result = client.search(

        query=f"{topic} explained for university exams",

        search_depth="basic",

        max_results=3
    )

    chunks = []

    for item in result["results"]:

        content = item.get("content", "")

        short_content = content[:1200]

        chunks.append(short_content)

    # STORE INSIDE VECTOR DB

    store_chunks(topic, chunks)

    return chunks