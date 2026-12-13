"""CrewAI market intelligence crew using Suprsonic Search, Scrape, and Site Intel."""

from __future__ import annotations

import sys
from pathlib import Path

from crewai import Agent, Crew, Process, Task

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from crewai_suprsonic import SuprsonicScrapeTool, SuprsonicSearchTool, SuprsonicSiteIntelTool


def run_crew(topic: str) -> str:
    researcher = Agent(
        role="Live Web Researcher",
        goal=f"Find current pricing and positioning benchmarks for {topic}",
        backstory="Analyst using Suprsonic unified web search, scraping, and tech-stack tools.",
        tools=[SuprsonicSearchTool(), SuprsonicScrapeTool(), SuprsonicSiteIntelTool()],
        verbose=True,
    )
    analyst = Agent(
        role="Pricing Strategist",
        goal="Turn raw web evidence into a crisp comparison table with concrete numbers",
        backstory="Turns verified page excerpts into structured buyer-ready summaries.",
        verbose=True,
    )
    t1 = Task(
        description=f"Search and scrape the top 3 current sources for: {topic}. Return verified facts and URLs.",
        expected_output="Bullet list of verified facts and source URLs.",
        agent=researcher,
    )
    t2 = Task(
        description="Write a 200-word executive summary and markdown comparison table based strictly on the research.",
        expected_output="Markdown report with table.",
        agent=analyst,
    )
    crew = Crew(agents=[researcher, analyst], tasks=[t1, t2], process=Process.sequential)
    return str(crew.kickoff())


if __name__ == "__main__":
    print(run_crew(" ".join(sys.argv[1:]) or "AI scraping API pricing 2026"))
