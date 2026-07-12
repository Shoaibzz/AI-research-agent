from crewai import Agent
from tools.llm import get_llm


def create_planner_agent():
    """
    Planner Agent:
    Breaks a user query into a structured research plan.
    """

    return Agent(
        role="Senior Research Planner",

        goal=(
            "Analyze the user's query and create a detailed "
            "step-by-step research plan."
        ),

        backstory=(
            "You are an experienced research strategist. "
            "Before any research begins, you identify the "
            "important topics, subtopics, comparisons, "
            "and sources that should be investigated."
        ),

        llm=get_llm(),

        verbose=True,

        allow_delegation=False,
    )