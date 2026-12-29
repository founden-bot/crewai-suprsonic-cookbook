# crewai-suprsonic

Official **Suprsonic** integration for **CrewAI**: give your AI agents 11 production tools (Google Web & Maps search, JS/anti-bot scraping, cited deep research, B2B company & work-email enrichment, email verification, tech-stack intel, screenshots, audio/video/YouTube transcription, natural text-to-speech, and AI image generation) behind **one API key**.

## Install

```bash
pip install crewai-suprsonic
```

## Quick Start

```python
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
```

## Capabilities Included (11 Tools, 1 Key)

- **Web Search & Google Maps** (`search`): Google SERP, News, Scholar, Shopping, Maps, and AI-synthesized search
- **Web Scraping** (`scrape`): Fast HTML, JS-rendered, or anti-bot pages returned as clean Markdown
- **Deep Research** (`research`): Multi-step cited web research reports
- **B2B Enrichment** (`enrich_company`, `find_email`, `verify_email`, `site_intel`): Company metadata, verified work emails ($0 on misses), MX/disposable verification, and tech-stack/WHOIS/DNS intel
- **Screenshots** (`screenshot`): Rendered full-page or viewport captures
- **Voice, Audio & Images** (`transcribe`, `tts`, `generate_image`): Speaker-diarized audio/video/YouTube transcription, text-to-speech, and AI image generation

## API Key & Prepaid Stripe Credit Packs

Start with **25 free credits (no card required)** at [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key?utm_source=pypi&utm_medium=crewai&utm_campaign=readme).
Every failed API call bills **$0**, and one-time prepaid credit packs are **valid for 12 months** (instant Stripe checkout with automatic invoice PDF):

- [**Pro Pack ($99)** -- 9,000 credits (+10% bonus)](https://suprsonic.ai/get-api-key?buy_pack=pro_99&utm_source=pypi&utm_medium=crewai&utm_campaign=readme)
- [**Growth Pack ($250)** -- 23,000 credits (+15% bonus)](https://suprsonic.ai/get-api-key?buy_pack=volume_250&utm_source=pypi&utm_medium=crewai&utm_campaign=readme)
- [**Scale Pack ($1,000)** -- 96,000 credits (+20% bonus)](https://suprsonic.ai/get-api-key?buy_pack=volume_1000&utm_source=pypi&utm_medium=crewai&utm_campaign=readme)
- [**$50 Pack ($50)** -- 4,500 credits (+5% bonus)](https://suprsonic.ai/get-api-key?buy_pack=pro_50&utm_source=pypi&utm_medium=crewai&utm_campaign=readme)
- [**Builder Pack ($25)** -- 2,000 credits](https://suprsonic.ai/get-api-key?buy_pack=builder_2000&utm_source=pypi&utm_medium=crewai&utm_campaign=readme)
- [All plans, prepaid $25-$2,500 dollar balances, and volume pricing](https://suprsonic.ai/plans?utm_source=pypi&utm_medium=crewai&utm_campaign=readme)
- Hosted remote MCP server (`https://suprsonic.ai/v1/mcp`): [suprsonic.ai/mcp](https://suprsonic.ai/mcp?utm_source=pypi&utm_medium=crewai&utm_campaign=readme)

## Links

- Documentation: [suprsonic.ai/docs/api](https://suprsonic.ai/docs/api?utm_source=pypi&utm_medium=crewai&utm_campaign=readme)
- Framework Guide: [https://suprsonic.ai/integrations/crewai](https://suprsonic.ai/integrations/crewai?utm_source=pypi&utm_medium=crewai&utm_campaign=readme)
- Source Code: [github.com/founden-bot/crewai-suprsonic-cookbook](https://github.com/founden-bot/crewai-suprsonic-cookbook-cookbook)
