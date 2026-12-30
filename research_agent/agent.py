
import os

from crewai import Agent, LLM

from research_agent.tools import DuckDuckGoSearchTool


def create_research_agent():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. "
            "Please configure it in Streamlit Secrets."
        )

    # Connect CrewAI to Groq
    llm = LLM(

        model="openai/openai/gpt-oss-120b",

        custom_openai=True,

        base_url="https://api.groq.com/openai/v1",

        api_key=api_key,

        temperature=0.3,

        max_completion_tokens=6000,

        timeout=180,

        max_retries=2
    )

    # Initialize search tool
    search_tool = DuckDuckGoSearchTool(
        max_results=5
    )

    # Create ONE AI agent
    research_agent = Agent(

        role="Senior AI Research Analyst",

        goal=(
            "Research academic and technical topics using "
            "relevant online sources and generate accurate, "
            "structured and professional research reports."
        ),

        backstory=(
            "You are an experienced research analyst specializing "
            "in technology, artificial intelligence, computer "
            "science and academic research. You carefully examine "
            "online information, compare sources and prepare "
            "evidence-based research reports."
        ),

        llm=llm,

        tools=[search_tool],

        verbose=True,

        allow_delegation=False,

        max_iter=8
    )

    return research_agent
