
# 🔬 AI Research Assistant

An AI-powered research report generator built using
CrewAI, Groq GPT-OSS 120B, DuckDuckGo and Streamlit.

## Overview

The application uses a single AI research agent to
search online information, analyze research findings
and generate structured academic reports.

## Features

- Single AI research agent
- Groq GPT-OSS 120B integration
- DuckDuckGo web search
- Research topic analysis
- Structured research report generation
- Short, Medium and Comprehensive report options
- Clickable source references
- Markdown report download
- Professional Streamlit interface

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| CrewAI | AI agent framework |
| Groq | LLM provider |
| GPT-OSS 120B | AI model |
| DDGS | Web search |
| Streamlit | User interface |

## Project Structure

```text
ai-research-agent/
│
├── research_agent/
│   ├── __init__.py
│   ├── tools.py
│   ├── agent.py
│   ├── task.py
│   └── crew.py
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── requirements.txt
├── runtime.txt
├── .gitignore
└── README.md
```

## Installation

Install Python 3.12 and clone this repository.

Create a virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

## API Configuration

Create a Groq API key and configure:

```text
GROQ_API_KEY=your_groq_api_key
```

For Streamlit Community Cloud, add the key
under application Secrets.

## Run the Application

```bash
streamlit run app.py
```

## Deployment

The application is designed for deployment
on Streamlit Community Cloud.

Connect this GitHub repository, configure
GROQ_API_KEY in Secrets and deploy app.py.

## Limitations

- Search results may vary.
- Search services may occasionally be unavailable.
- Search snippets are not substitutes for reading
  original academic papers.
- Generated reports should be reviewed before
  academic or professional use.

## License

MIT
