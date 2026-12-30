
from crewai import Task


def create_research_task(agent, topic, report_length):

    length_instructions = {

        "Short": "Write approximately 800-1200 words.",

        "Medium": "Write approximately 1500-2200 words.",

        "Comprehensive": (
            "Write a detailed report of approximately "
            "2500-3500 words."
        )
    }

    selected_length = length_instructions.get(
        report_length,
        length_instructions["Medium"]
    )

    research_task = Task(

        description=f"""
You are responsible for researching and writing a
professional academic research report.

RESEARCH TOPIC:
{topic}

REPORT LENGTH:
{selected_length}

YOUR WORK:

1. Research the given topic using the DuckDuckGo
   Research Search tool.

2. Search for different aspects of the topic.
   Do not rely on only one search query.

3. Collect relevant information from multiple sources.

4. Analyze the collected information and identify:
   - Important concepts
   - Background information
   - Current applications
   - Research findings
   - Benefits
   - Challenges and limitations
   - Future developments

5. Compare information from different sources
   where possible.

6. Organize the findings into a professional report.

REPORT STRUCTURE:

# Research Report: [Topic]

## 1. Abstract

Provide a concise overview of the research.

## 2. Introduction

Explain the topic and its importance.

## 3. Background and Overview

Discuss the history, development and fundamental concepts.

## 4. Detailed Research and Analysis

Present the main research findings in organized subsections.

## 5. Applications and Use Cases

Explain real-world applications.

## 6. Benefits and Opportunities

Discuss the advantages and potential opportunities.

## 7. Challenges and Limitations

Discuss technical, ethical, practical and other relevant
limitations.

## 8. Future Scope

Discuss potential future developments.

## 9. Conclusion

Summarize the most important findings.

## 10. References

Provide numbered references with clickable source URLs.

RESEARCH QUALITY RULES:

- Base factual claims on information found in search results.
- Use original source URLs whenever available.
- Include citations near the claims they support.
- Never invent URLs, research papers, authors or statistics.
- Never describe a source as peer-reviewed unless verified.
- Do not claim that a source was fully examined if only
  its search-result summary was available.
- Identify conflicting information when encountered.
- If information cannot be verified, say so.
- Avoid repeating the same information.
- Use professional academic English.
- Use Markdown headings and readable paragraphs.

The final output must be a complete research report.
""",

        expected_output=f"""
A professional Markdown research report about {topic}.

The report must follow the specified structure,
respect the selected length as closely as possible,
and include numbered references with source URLs.
""",

        agent=agent,

        markdown=True
    )

    return research_task
