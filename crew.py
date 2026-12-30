
from crewai import Crew, Process

from research_agent.agent import create_research_agent

from research_agent.task import create_research_task


def generate_research_report(topic, report_length):

    # Create our single research agent
    agent = create_research_agent()

    # Create the research task
    task = create_research_task(

        agent=agent,

        topic=topic,

        report_length=report_length
    )

    # Create the CrewAI crew
    research_crew = Crew(

        agents=[agent],

        tasks=[task],

        process=Process.sequential,

        verbose=True
    )

    # Execute the research task
    result = research_crew.kickoff()

    # Return the generated report
    return result.raw
