"""CrewAI audio transcription + voice summary crew on one Suprsonic key."""

from __future__ import annotations

import sys
from pathlib import Path

from crewai import Agent, Crew, Process, Task

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from crewai_suprsonic import SuprsonicTTSTool, SuprsonicTranscribeTool


def run_audio_crew(audio_url: str) -> str:
    producer = Agent(
        role="Audio Content Producer",
        goal="Transcribe an episode with speaker labels and produce a 30-second spoken audio teaser",
        backstory="Uses Suprsonic transcription and TTS on one non-expiring credit balance.",
        tools=[SuprsonicTranscribeTool(), SuprsonicTTSTool()],
        verbose=True,
    )
    task = Task(
        description=f"Transcribe {audio_url}, summarize the top 3 takeaways in 50 words, and synthesize an MP3 teaser.",
        expected_output="Takeaways plus TTS response metadata.",
        agent=producer,
    )
    return str(Crew(agents=[producer], tasks=[task], process=Process.sequential).kickoff())


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com/sample.mp3"
    print(run_audio_crew(url))
