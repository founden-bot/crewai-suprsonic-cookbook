"""CrewAI BaseTool wrappers backed by one SUPRSONIC_API_KEY."""

from __future__ import annotations

import json
import os
from typing import Any, Type

import httpx
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

BASE_URL = "https://suprsonic.ai"
USER_AGENT = "crewai-suprsonic-cookbook/0.1.0"


def _call(path: str, payload: dict[str, Any]) -> str:
    key = os.environ.get("SUPRSONIC_API_KEY", "").strip()
    if not key:
        raise ValueError("Set SUPRSONIC_API_KEY (25 free credits at https://suprsonic.ai/get-api-key).")
    with httpx.Client(timeout=45.0) as client:
        r = client.post(
            f"{BASE_URL}{path}",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": USER_AGENT},
            json=payload,
        )
        r.raise_for_status()
        return json.dumps(r.json().get("data"), ensure_ascii=False)[:6000]


class SearchArgs(BaseModel):
    query: str = Field(..., description="Google search query")
    mode: str = Field(default="serp", description="serp, ai, or deep")
    vertical: str = Field(default="web", description="web, news, scholar, shopping, maps, or reviews")
    num_results: int = Field(default=5, description="Max results up to 10")


class SuprsonicSearchTool(BaseTool):
    name: str = "suprsonic_search"
    description: str = "Search Google Web, News, Scholar, Shopping, or Maps via Suprsonic ($3/1k SERP)."
    args_schema: Type[BaseModel] = SearchArgs

    def _run(self, query: str, mode: str = "serp", vertical: str = "web", num_results: int = 5) -> str:
        return _call("/v1/search", {"query": query, "mode": mode, "vertical": vertical, "num_results": num_results})


class ScrapeArgs(BaseModel):
    url: str = Field(..., description="Public URL to scrape")
    mode: str = Field(default="fast", description="fast ($1/1k), standard ($5/1k JS), or thorough ($25/1k)")


class SuprsonicScrapeTool(BaseTool):
    name: str = "suprsonic_scrape"
    description: str = "Extract clean Markdown from any URL using Suprsonic."
    args_schema: Type[BaseModel] = ScrapeArgs

    def _run(self, url: str, mode: str = "fast") -> str:
        return _call("/v1/scrape", {"url": url, "mode": mode, "output": "markdown"})


class DomainArgs(BaseModel):
    domain: str = Field(..., description="Company domain, e.g. stripe.com")


class SuprsonicCompanyTool(BaseTool):
    name: str = "suprsonic_company_enrich"
    description: str = "Enrich a B2B company profile by domain ($10/1k vs $100/1k PDL)."
    args_schema: Type[BaseModel] = DomainArgs

    def _run(self, domain: str) -> str:
        return _call("/v1/companies/find", {"domain": domain})


class SuprsonicSiteIntelTool(BaseTool):
    name: str = "suprsonic_site_intel"
    description: str = "Inspect website tech stack, WHOIS, DNS, and security headers ($2/1k)."
    args_schema: Type[BaseModel] = DomainArgs

    def _run(self, domain: str) -> str:
        return _call("/v1/sites/intel", {"domain": domain, "mode": "overview"})


class EmailArgs(BaseModel):
    email: str = Field(..., description="Work email address to verify via live SMTP")


class SuprsonicEmailVerifyTool(BaseTool):
    name: str = "suprsonic_email_verify"
    description: str = "Verify email deliverability and catch-all status in real time ($6/1k)."
    args_schema: Type[BaseModel] = EmailArgs

    def _run(self, email: str) -> str:
        return _call("/v1/emails/verify", {"email": email})


class TranscribeArgs(BaseModel):
    audio_url: str = Field(..., description="Public audio or YouTube URL to transcribe")
    speaker_labels: bool = Field(default=True, description="Enable speaker diarization")


class SuprsonicTranscribeTool(BaseTool):
    name: str = "suprsonic_transcribe"
    description: str = "Transcribe audio or YouTube URLs with speaker labels on one Suprsonic key."
    args_schema: Type[BaseModel] = TranscribeArgs

    def _run(self, audio_url: str, speaker_labels: bool = True) -> str:
        return _call("/v1/audio/transcribe", {"audio_url": audio_url, "speaker_labels": speaker_labels})


class TTSArgs(BaseModel):
    text: str = Field(..., description="Text to synthesize into spoken MP3 audio")


class SuprsonicTTSTool(BaseTool):
    name: str = "suprsonic_tts"
    description: str = "Synthesize natural speech (MP3/WAV) using Suprsonic TTS."
    args_schema: Type[BaseModel] = TTSArgs

    def _run(self, text: str) -> str:
        return _call("/v1/speech/synthesize", {"text": text, "encoding": "mp3"})
