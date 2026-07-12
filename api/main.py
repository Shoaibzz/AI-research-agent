from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
from datetime import datetime

from crew.crew import create_research_crew

app = FastAPI(
    title="AI Research Agent",
    version="1.0.0"
)

class ResearchRequest(BaseModel):
    question: str

from pathlib import Path
from datetime import datetime

...

@app.post("/research")
def research(request: ResearchRequest):

    crew = create_research_crew(request.question)

    result = crew.kickoff()

    Path("reports").mkdir(exist_ok=True)

    filename = datetime.now().strftime("%Y%m%d_%H%M%S.md")

    with open(f"reports/{filename}", "w", encoding="utf-8") as f:
        f.write(str(result))

    return {
        "question": request.question,
        "report": str(result),
        "saved_as": filename
    }

    
    
Path("reports").mkdir(exist_ok=True)

filename = datetime.now().strftime("%Y%m%d_%H%M%S.md")

with open(
    f"reports/{filename}",
    "w",
    encoding="utf-8"
) as f:

    f.write(str(result))