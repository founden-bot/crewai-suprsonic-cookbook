# CrewAI + Suprsonic Cookbook

Seven drop-in **CrewAI `BaseTool`** classes and three complete multi-agent crews running on **one `SUPRSONIC_API_KEY`**:

- **7 reusable tools** (`src/crewai_suprsonic/tools.py`): `SuprsonicSearchTool`, `SuprsonicScrapeTool`, `SuprsonicCompanyTool`, `SuprsonicEmailVerifyTool`, `SuprsonicSiteIntelTool`, `SuprsonicTranscribeTool`, `SuprsonicTTSTool`.
- **3 starter crews**:
  1. `examples/market_intel_crew.py`: Live SERP + Markdown scrape + site tech-stack research crew.
  2. `examples/agency_prospect_crew.py`: B2B account enrichment + live SMTP email verification crew.
  3. `examples/podcast_repurpose_crew.py`: Speaker-labeled audio/YouTube transcription + MP3 voice teaser crew.

## Quickstart

```bash
pip install -e .
export SUPRSONIC_API_KEY="omk_your_key_here"  # 25 free credits: https://suprsonic.ai/get-api-key
python smoke_test.py
```

## Cost Comparison: One Suprsonic Key vs Fragmented Agent APIs

Instead of paying 5 to 6 separate monthly SaaS minimums ($460+/month before real usage), every example in this repository runs on **one `SUPRSONIC_API_KEY`** and one **non-expiring prepaid balance** ($0/month minimum):

| Workload | Separate Vendor Typical Cost | Suprsonic Volume Balance Rate | Savings |
|---|---|---|---|
| Web scraping to Markdown (fast / JS) | Firecrawl / Apify ($16-$49+/mo + per-page) | **$1 / 1k** (fast) or **$5 / 1k** (full JS) | Up to 80%+ |
| Google SERP Search (Web, News, Scholar, Shopping) | SerpAPI ($15 / 1k on Developer plan) | **$3 / 1k** | **80% cheaper** |
| Google Maps Places & Reviews | SerpAPI Maps ($15 / 1k) | **$6 / 1k** | **60% cheaper** |
| Email Verification (real-time SMTP) | ZeroBounce ONE ($9.90 / 1k) | **$6 / 1k** | **39% cheaper** |
| B2B Company Enrichment | People Data Labs ($100 / 1k) | **$10 / 1k** | **90% cheaper** |
| Website Tech Stack, WHOIS & DNS | BuiltWith ($14.90 / 1k) | **$2 / 1k** | **86.6% cheaper** |
| Headless PNG Screenshots | Separate screenshot SaaS ($29-$79/mo) | **$15 / 1k** (1 credit/call) | No separate sub |
| Voice TTS, STT & Speaker-Labeled Audio/YouTube Transcription | Separate ElevenLabs + Deepgram billing | **2-3 credits/call** on the same balance | One key, zero minimums |

### What Suprsonic Credits Actually Buy (Plain English)
- **Free start:** 25 free credits on signup, no credit card required.
- **One-time prepaid credit packs (never expire, no monthly subscription):**
  - **$25 Starter Balance** ([`balance_25`](https://suprsonic.ai/app/api?buy_pack=balance_25&utm_source=github&utm_medium=cookbook&utm_campaign=crewai-suprsonic-cookbook)) or **$25 Builder Pack** (2,000 credits)
  - **$99 Pro Pack** ([`pro_99`](https://suprsonic.ai/app/api?buy_pack=pro_99&utm_source=github&utm_medium=cookbook&utm_campaign=crewai-suprsonic-cookbook)): **9,000 credits (+10% bonus)** for production agent & agency builds
  - **$250 Growth Pack** ([`volume_250`](https://suprsonic.ai/app/api?buy_pack=volume_250&utm_source=github&utm_medium=cookbook&utm_campaign=crewai-suprsonic-cookbook)): **23,000 credits (+15% bonus)** or **$250 / $500 Volume Balances** ([`balance_250`](https://suprsonic.ai/app/api?buy_pack=balance_250&utm_source=github&utm_medium=cookbook&utm_campaign=crewai-suprsonic-cookbook) / [`balance_500`](https://suprsonic.ai/app/api?buy_pack=balance_500&utm_source=github&utm_medium=cookbook&utm_campaign=crewai-suprsonic-cookbook)) billed directly at the per-1,000 rates above.
- **Licensing:** Credits cover product-embedded and client-workflow usage inside your apps, agents, and internal pipelines (not raw API resale).

