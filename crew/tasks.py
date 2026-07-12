from crewai import Task

from agents.planner import create_planner_agent
from agents.researcher import create_researcher_agent
from agents.critic import create_critic_agent
from agents.writer import create_writer_agent


def planning_task(question: str):

    planner = create_planner_agent()

    return Task(
        description=f"""
Analyze the following user question:

{question}

Create a structured research plan.
""",
        expected_output="""
A numbered research plan covering all important research areas.
""",
        agent=planner,
    )


def research_task(plan_task):

    researcher = create_researcher_agent()

    return Task(
        description="""
Using the research plan from the previous task,
perform detailed research.

Use the available search tools.

Collect:
- Important facts
- Comparisons
- Recent updates
- References
""",
        expected_output="""
A detailed research document with references.
""",
        agent=researcher,
        context=[plan_task],
    )


def critic_task(research):

    critic = create_critic_agent()

    return Task(
        description="""
Review the research.

Check for:

- Missing information
- Weak evidence
- Missing comparisons
- Missing references
- Accuracy
""",
        expected_output="""
A review of the research with strengths,
weaknesses and suggestions.
""",
        agent=critic,
        context=[research],
    )


def writer_task(review):

    writer = create_writer_agent()

    return Task(
        description="""
Create a professional markdown report.

Include:

1. Executive Summary

2. Background

3. Key Findings

4. Technical Analysis

5. Advantages

6. Limitations

7. Conclusion

8. References
""",
        expected_output="""
A complete markdown report.
""",
        agent=writer,
        context=[review],
    )