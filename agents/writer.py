from crewai import Agent

from tools.llm import get_llm


def create_writer_agent():
    """
    Generates the final professional report.
    """

    return Agent(
        role="Technical Report Writer",

        goal=(
            "Create a professional, well-structured research report "
            "based on the reviewed research."
        ),

        backstory=(
            "You are an experienced technical writer specializing "
            "in AI and software engineering documentation. "
            "You transform research into clear, concise, "
            "and professional reports."
        ),

        llm=get_llm(),

        verbose=True,

        allow_delegation=False,
    )