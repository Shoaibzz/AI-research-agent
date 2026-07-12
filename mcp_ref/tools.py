from tools.search_tool import TavilySearchTool

search_tool = TavilySearchTool()


def web_search(query: str):
    """
    Search the web using Tavily.
    """
    return search_tool.run(query)