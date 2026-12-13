from crewai import Agent
from crewai_suprsonic import get_suprsonic_tools

# Set SUPRSONIC_API_KEY (25 free credits at https://suprsonic.ai/get-api-key)
tools = get_suprsonic_tools()
researcher = Agent(
    role="Market & Voice AI Researcher",
    goal="Find leads, verify emails, scrape competitor pages, and transcribe calls",
    backstory="Uses Suprsonic unified API for web data, enrichment, voice, and images.",
    tools=tools,
)
