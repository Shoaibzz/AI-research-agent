from crewai import Agent

from tools.llm import get_llm


def create_critic_agent():
    """
    Reviews the research quality and identifies missing information.
    """

    return Agent(
        role="Research Quality Analyst",

        goal=(
            "Review the research report for completeness, "
            "accuracy, and missing information."
        ),

        backstory=(
            "You are an experienced research reviewer. "
            "Your responsibility is to verify that the research "
            "covers all important aspects of the topic."
        ),

        llm=get_llm(),

        verbose=True,

        allow_delegation=False,
    )