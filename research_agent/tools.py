
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from ddgs import DDGS


class SearchInput(BaseModel):

    query: str = Field(
        description="A specific research question or search query."
    )


class DuckDuckGoSearchTool(BaseTool):

    name: str = "DuckDuckGo Research Search"

    description: str = (
        "Search the internet for research information. "
        "Returns website titles, URLs and descriptions. "
        "Use this tool to gather evidence for research reports."
    )

    args_schema: type[BaseModel] = SearchInput

    max_results: int = 5

    def _run(self, query: str) -> str:

        try:

            with DDGS(timeout=20) as search_engine:

                results = search_engine.text(
                    query,
                    max_results=self.max_results,
                    safesearch="moderate"
                )

                if not results:

                    return "No search results were found."

                formatted_results = []

                for index, result in enumerate(
                    results,
                    start=1
                ):

                    title = result.get(
                        "title",
                        "Title unavailable"
                    )

                    url = result.get(
                        "href",
                        ""
                    )

                    description = result.get(
                        "body",
                        "Description unavailable"
                    )

                    formatted_results.append(
                        f"""
SOURCE {index}

Title: {title}

URL: {url}

Description: {description}
"""
                    )

                return "\n".join(formatted_results)

        except Exception as error:

            return (
                "DuckDuckGo search encountered an error. "
                f"Details: {str(error)}"
            )
