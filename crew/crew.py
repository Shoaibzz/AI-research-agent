from crewai import Crew, Process

from agents.planner import create_planner_agent
from agents.researcher import create_researcher_agent
from agents.critic import create_critic_agent
from agents.writer import create_writer_agent

from crew.tasks import (
    planning_task,
    research_task,
    critic_task,
    writer_task,
)


def create_research_crew(question):

    planner = create_planner_agent()
    researcher = create_researcher_agent()
    critic = create_critic_agent()
    writer = create_writer_agent()

    plan = planning_task(question)

    research = research_task(plan)

    review = critic_task(research)

    report = writer_task(review)

    return Crew(
        agents=[
            planner,
            researcher,
            critic,
            writer,
        ],

        tasks=[
            plan,
            research,
            review,
            report,
        ],

        process=Process.sequential,

        verbose=True,
    )