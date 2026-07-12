# 🤖 AI Research Agent

A production-style multi-agent AI Research Assistant built using **CrewAI**, **FastAPI**, **Streamlit**, **Gemini**, **Tavily Search**, and **Model Context Protocol (MCP)**.

The system uses multiple specialized AI agents that collaborate to research a topic, critique the findings, and generate a professional report.

---

## 🚀 Features

- Multi-Agent AI Workflow using CrewAI
- Planner Agent
- Researcher Agent
- Critic Agent
- Writer Agent
- Tavily Web Search
- Wikipedia Search
- ArXiv Research
- Official MCP Filesystem Integration
- FastAPI REST API
- Streamlit UI
- Markdown Report Generation
- Modular Project Structure

---

# 🏗️ Architecture

```text
                   User
                     │
                     ▼
                Streamlit UI
                     │
                     ▼
                 FastAPI API
                     │
                     ▼
              CrewAI Research Crew
                     │
      ┌──────────────┼──────────────┐
      ▼              ▼              ▼
 Planner       Researcher        Critic
                     │
                     ▼
                 Writer Agent
                     │
                     ▼
             Final Research Report
                     │
         ┌───────────┼─────────────┐
         ▼           ▼             ▼
     Tavily     Wikipedia      ArXiv
                     │
                     ▼
           MCP Filesystem Server
```

---

# 🧠 Agents

## 📌 Planner Agent

- Understands the user query
- Creates a structured research plan
- Breaks complex problems into smaller tasks

---

## 🔍 Researcher Agent

Researches using:

- Tavily Search
- Wikipedia
- ArXiv
- MCP Filesystem Tools

Collects:

- Facts
- Statistics
- References
- Recent updates

---

## 🧐 Critic Agent

Reviews the research and checks for:

- Missing information
- Weak evidence
- Missing references
- Factual consistency

---

## ✍️ Writer Agent

Creates a professional report including:

- Executive Summary
- Background
- Technical Analysis
- Key Findings
- Conclusion
- References

---

# ⚙️ Tech Stack

- Python
- CrewAI
- Google Gemini
- Tavily Search API
- MCP (Model Context Protocol)
- FastAPI
- Streamlit
- Pydantic

---

# 📁 Project Structure

```
AI_RESEARCH_AGENT/

agents/
│
├── planner.py
├── researcher.py
├── critic.py
└── writer.py

crew/
│
├── crew.py
└── tasks.py

tools/
│
├── llm.py
├── search_tool.py
├── wiki_tool.py
└── arxiv_tool.py

api/
└── main.py

ui/
└── streamlit_app.py

reports/

history/

test_crew.py
test_mcp.py

requirements.txt

README.md
```

---

# 🔄 Workflow

```
User Question

↓

Planner

↓

Researcher

↓

Web Search
Wikipedia
ArXiv
MCP Filesystem

↓

Critic

↓

Writer

↓

Professional Report
```

---

# 🔌 MCP Integration

This project integrates the official **Model Context Protocol (MCP)** using CrewAI's MCP Adapter.

The Researcher Agent dynamically discovers tools exposed by the Filesystem MCP Server, including:

- read_file
- write_file
- search_files
- list_directory
- directory_tree

This enables agents to access external tools through a standardized protocol instead of relying only on native Python tools.

---

# ▶️ Running the Project

## Clone

```bash
git clone https://github.com/<your-username>/AI_Research_Agent.git

cd AI_Research_Agent
```

---

## Create Virtual Environment

```bash
python -m venv research_env
```

Windows

```bash
research_env\Scripts\activate
```

Linux/Mac

```bash
source research_env/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env`

```env
GOOGLE_API_KEY=YOUR_KEY
TAVILY_API_KEY=YOUR_KEY
```

---

## Run FastAPI

```bash
uvicorn api.main:app --reload
```

---

## Run Streamlit

```bash
streamlit run ui/streamlit_app.py
```

---

# 📸 Screenshots

Add screenshots of:

- Streamlit UI
- FastAPI Swagger
- CrewAI Logs
- Final Report

---

# 🚀 Future Improvements

- GitHub MCP
- PostgreSQL MCP
- Docker Deployment
- Authentication
- Chat History
- PDF Export
- Memory
- Multi-user Support

---

# 👨‍💻 Author

**Mohammed Shoaib**