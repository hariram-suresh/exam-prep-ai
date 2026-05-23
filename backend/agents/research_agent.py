import os
from tavily import TavilyClient
from dotenv import load_dotenv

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

    combined_content = ""

    for item in result["results"]:

        content = item.get("content", "")

        combined_content += (
            content[:1000] + "\n"
        )

    return combined_content