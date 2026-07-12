from crewai.tools import BaseTool
from tavily import TavilyClient

from config import TAVILY_API_KEY


class TavilySearchTool(BaseTool):
    name: str = "Web Search Tool"
    description: str = (
        "Searches the internet for the latest information "
        "using Tavily Search."
    )

    def _run(self, query: str) -> str:
        client = TavilyClient(api_key=TAVILY_API_KEY)

        results = client.search(
            query=query,
            max_results=5
        )

        formatted_results = []

        for result in results["results"]:
            formatted_results.append(
                f"""
Title: {result['title']}
URL: {result['url']}
Content:
{result['content']}
"""
            )

        return "\n\n".join(formatted_results)