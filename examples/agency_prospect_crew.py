"""CrewAI B2B agency prospecting & verification crew on one Suprsonic key."""

from __future__ import annotations

import sys
from pathlib import Path

from crewai import Agent, Crew, Process, Task

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from crewai_suprsonic import SuprsonicCompanyTool, SuprsonicEmailVerifyTool, SuprsonicSiteIntelTool


def run_prospect_crew(domain: str, email: str) -> str:
    enricher = Agent(
        role="B2B Account Researcher",
        goal="Enrich company profile, tech stack, and verify contact deliverability",
        backstory="Uses Suprsonic unified enrichment ($10/1k) and SMTP verification ($6/1k).",
        tools=[SuprsonicCompanyTool(), SuprsonicSiteIntelTool(), SuprsonicEmailVerifyTool()],
        verbose=True,
    )
    task = Task(
        description=f"Enrich {domain}, inspect its tech stack, and verify {email}. Summarize whether it is qualified.",
        expected_output="JSON-like qualification note with verified email status and stack highlights.",
        agent=enricher,
    )
    return str(Crew(agents=[enricher], tasks=[task], process=Process.sequential).kickoff())


if __name__ == "__main__":
    dom = sys.argv[1] if len(sys.argv) > 1 else "suprsonic.ai"
    addr = sys.argv[2] if len(sys.argv) > 2 else "support@suprsonic.ai"
    print(run_prospect_crew(dom, addr))
