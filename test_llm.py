from tools.llm import get_llm

llm = get_llm()

response = llm.call("Who won the FIFA World Cup 2022?")

print(response)