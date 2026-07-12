from crewai.tools import BaseTool
import wikipedia


class WikipediaTool(BaseTool):

    name: str = "Wikipedia Search"

    description: str = "Searches Wikipedia."

    def _run(self, query: str):

        try:

            return wikipedia.summary(query, sentences=5)

        except Exception as e:

            return str(e)