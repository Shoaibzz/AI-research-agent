from tools.search_tool import TavilySearchTool

tool = TavilySearchTool()

response = tool.run("Latest AI Agent frameworks")

print(response)