import os
from crewai import Agent
from crewai_tools import MCPServerAdapter
from mcp import StdioServerParameters

from tools.llm import get_llm
from tools.search_tool import TavilySearchTool
from tools.wiki_tool import WikipediaTool
from tools.arxiv_tool import arxiv_tool


def create_researcher_agent():

    server_params = StdioServerParameters(
        command="npx",
        args=[
            "-y",
            "@modelcontextprotocol/server-filesystem",
            "."
        ],
        env=os.environ,
    )

    mcp_tools = MCPServerAdapter(server_params).__enter__()

    return Agent(
        role="Senior AI Researcher",

        goal="Perform deep research using web search, academic papers, Wikipedia, and local project files.",

        backstory=(
            "You are an experienced AI researcher capable of gathering "
            "information from multiple reliable sources."
        ),

        llm=get_llm(),

        tools=[
            TavilySearchTool(),
            WikipediaTool(),
            arxiv_tool,
            *mcp_tools
        ],

        verbose=True,

        allow_delegation=False,
    )