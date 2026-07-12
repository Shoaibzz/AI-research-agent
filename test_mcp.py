import os

from mcp import StdioServerParameters
from crewai_tools import MCPServerAdapter
from crewai import Agent, Task, Crew, Process

from tools.llm import get_llm

server_params = StdioServerParameters(
    command="npx",
    args=[
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "."
    ],
    env=os.environ,
)
with MCPServerAdapter(server_params) as tools:
    print("MCP Connected Successfully!")
    print(f"Number of tools: {len(tools)}")

    for tool in tools:
        print(tool.name)