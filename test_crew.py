from crew.crew import create_research_crew

crew = create_research_crew(
    "Compare CrewAI and LangGraph for building enterprise AI agents."
)

result = crew.kickoff()

print("\n" + "=" * 80)
print("FINAL REPORT")
print("=" * 80)
print(result)