"""Suprsonic tools for CrewAI multi-agent workflows."""
from __future__ import annotations

from typing import Any, Type
from pydantic import BaseModel, Field

from ._core import CLIENT_NAME, SuprsonicToolkitCore, format_result

try:
    from crewai.tools import BaseTool as _BaseTool  # type: ignore[import-not-found]
except ImportError:
    class _BaseTool(BaseModel):  # type: ignore[no-redef]
        """Fallback BaseTool compatible with CrewAI when crewai is installed separately."""
        name: str
        description: str
        args_schema: Type[BaseModel] | None = None

        def run(self, *args: Any, **kwargs: Any) -> str:
            return self._run(*args, **kwargs)

        def _run(self, *args: Any, **kwargs: Any) -> str:
            raise NotImplementedError


class SearchInput(BaseModel):
    query: str = Field(..., description="Search query for Google Web, News, Scholar, Shopping, or Maps.")
    mode: str = Field("serp", description="Search mode: serp, ai, or deep.")
    vertical: str = Field("web", description="Vertical: web, news, scholar, shopping, or maps.")
    num_results: int = Field(5, description="Number of results to return.")
    country: str = Field("us", description="Two-letter country code.")


class ScrapeInput(BaseModel):
    url: str = Field(..., description="Public URL to scrape.")
    mode: str = Field("fast", description="Scrape mode: fast, standard (JS), or thorough (anti-bot).")
    output: str = Field("markdown", description="Output format: markdown or html.")


class ResearchInput(BaseModel):
    query: str = Field(..., description="Research topic for multi-source cited synthesis.")
    depth: str = Field("standard", description="Research depth: standard or deep.")
    max_sources: int = Field(10, description="Maximum sources to synthesize.")


class DomainInput(BaseModel):
    domain: str = Field(..., description="Company domain, e.g. stripe.com.")


class EmailFindInput(BaseModel):
    first_name: str = Field(..., description="Person's first name.")
    last_name: str = Field(..., description="Person's last name.")
    domain: str = Field(..., description="Company domain.")


class EmailVerifyInput(BaseModel):
    email: str = Field(..., description="Email address to verify.")


class SiteIntelInput(BaseModel):
    domain: str = Field(..., description="Website domain to inspect.")
    mode: str = Field("overview", description="Mode: overview or tech-stack.")


class ScreenshotInput(BaseModel):
    url: str = Field(..., description="Public URL to screenshot.")
    full_page: bool = Field(False, description="Capture full page height.")


class TranscribeInput(BaseModel):
    audio_url: str = Field(..., description="Public audio, video, or YouTube URL to transcribe.")
    language: str = Field("en", description="Language code.")
    speaker_labels: bool = Field(True, description="Include speaker diarization.")


class TTSInput(BaseModel):
    text: str = Field(..., description="Text to convert to speech audio.")
    voice_model: str | None = Field(None, description="Optional voice model name.")
    encoding: str = Field("mp3", description="Audio encoding: mp3 or linear16.")


class ImageGenInput(BaseModel):
    prompt: str = Field(..., description="Image generation prompt.")
    aspect_ratio: str = Field("1:1", description="Aspect ratio such as 1:1, 16:9, or 9:16.")


class _SuprsonicBaseTool(_BaseTool):
    api_key: str | None = None
    base_url: str = "https://suprsonic.ai"

    def _core(self) -> SuprsonicToolkitCore:
        return SuprsonicToolkitCore(api_key=self.api_key, base_url=self.base_url)


class SuprsonicSearchTool(_SuprsonicBaseTool):
    name: str = "suprsonic_search"
    description: str = "Search Google Web, News, Scholar, Shopping, or Maps via Suprsonic on one API key."
    args_schema: Type[BaseModel] = SearchInput

    def _run(self, query: str, mode: str = "serp", vertical: str = "web", num_results: int = 5, country: str = "us") -> str:
        return format_result(self._core().search(query=query, mode=mode, vertical=vertical, num_results=num_results, country=country))


class SuprsonicScrapeTool(_SuprsonicBaseTool):
    name: str = "suprsonic_scrape"
    description: str = "Scrape any webpage into clean LLM-ready Markdown via Suprsonic."
    args_schema: Type[BaseModel] = ScrapeInput

    def _run(self, url: str, mode: str = "fast", output: str = "markdown") -> str:
        return format_result(self._core().scrape(url=url, mode=mode, output=output))


class SuprsonicResearchTool(_SuprsonicBaseTool):
    name: str = "suprsonic_research"
    description: str = "Run multi-step cited web research and synthesis via Suprsonic."
    args_schema: Type[BaseModel] = ResearchInput

    def _run(self, query: str, depth: str = "standard", max_sources: int = 10) -> str:
        return format_result(self._core().research(query=query, depth=depth, max_sources=max_sources))


class SuprsonicCompanyEnrichTool(_SuprsonicBaseTool):
    name: str = "suprsonic_enrich_company"
    description: str = "Enrich a company by domain with headcount, industry, headquarters, and social links."
    args_schema: Type[BaseModel] = DomainInput

    def _run(self, domain: str) -> str:
        return format_result(self._core().enrich_company(domain=domain))


class SuprsonicEmailFindTool(_SuprsonicBaseTool):
    name: str = "suprsonic_find_email"
    description: str = "Find a verified work email by person name and company domain (misses cost $0)."
    args_schema: Type[BaseModel] = EmailFindInput

    def _run(self, first_name: str, last_name: str, domain: str) -> str:
        return format_result(self._core().find_email(first_name=first_name, last_name=last_name, domain=domain))


class SuprsonicEmailVerifyTool(_SuprsonicBaseTool):
    name: str = "suprsonic_verify_email"
    description: str = "Verify email deliverability, MX records, and disposable status."
    args_schema: Type[BaseModel] = EmailVerifyInput

    def _run(self, email: str) -> str:
        return format_result(self._core().verify_email(email=email))


class SuprsonicSiteIntelTool(_SuprsonicBaseTool):
    name: str = "suprsonic_site_intel"
    description: str = "Inspect a domain's technology stack, WHOIS, DNS, and SSL."
    args_schema: Type[BaseModel] = SiteIntelInput

    def _run(self, domain: str, mode: str = "overview") -> str:
        return format_result(self._core().site_intel(domain=domain, mode=mode))


class SuprsonicScreenshotTool(_SuprsonicBaseTool):
    name: str = "suprsonic_screenshot"
    description: str = "Capture a rendered webpage screenshot via Suprsonic."
    args_schema: Type[BaseModel] = ScreenshotInput

    def _run(self, url: str, full_page: bool = False) -> str:
        return format_result(self._core().screenshot(url=url, full_page=full_page))


class SuprsonicTranscribeTool(_SuprsonicBaseTool):
    name: str = "suprsonic_transcribe"
    description: str = "Transcribe audio, video, or YouTube URLs with speaker labels and timestamps."
    args_schema: Type[BaseModel] = TranscribeInput

    def _run(self, audio_url: str, language: str = "en", speaker_labels: bool = True) -> str:
        return format_result(self._core().transcribe(audio_url=audio_url, language=language, speaker_labels=speaker_labels))


class SuprsonicTTSTool(_SuprsonicBaseTool):
    name: str = "suprsonic_tts"
    description: str = "Convert text to natural speech audio via Suprsonic."
    args_schema: Type[BaseModel] = TTSInput

    def _run(self, text: str, voice_model: str | None = None, encoding: str = "mp3") -> str:
        return format_result(self._core().tts(text=text, voice_model=voice_model, encoding=encoding))


class SuprsonicImageTool(_SuprsonicBaseTool):
    name: str = "suprsonic_generate_image"
    description: str = "Generate an AI image from a text prompt via Suprsonic."
    args_schema: Type[BaseModel] = ImageGenInput

    def _run(self, prompt: str, aspect_ratio: str = "1:1") -> str:
        return format_result(self._core().generate_image(prompt=prompt, aspect_ratio=aspect_ratio))


def get_suprsonic_tools(api_key: str | None = None, base_url: str = "https://suprsonic.ai") -> list[_SuprsonicBaseTool]:
    """Return all 11 CrewAI-compatible Suprsonic tools wired to one API key."""
    kw = {"api_key": api_key, "base_url": base_url}
    return [
        SuprsonicSearchTool(**kw),
        SuprsonicScrapeTool(**kw),
        SuprsonicResearchTool(**kw),
        SuprsonicCompanyEnrichTool(**kw),
        SuprsonicEmailFindTool(**kw),
        SuprsonicEmailVerifyTool(**kw),
        SuprsonicSiteIntelTool(**kw),
        SuprsonicScreenshotTool(**kw),
        SuprsonicTranscribeTool(**kw),
        SuprsonicTTSTool(**kw),
        SuprsonicImageTool(**kw),
    ]


__all__ = [
    "CLIENT_NAME",
    "SuprsonicSearchTool",
    "SuprsonicScrapeTool",
    "SuprsonicResearchTool",
    "SuprsonicCompanyEnrichTool",
    "SuprsonicEmailFindTool",
    "SuprsonicEmailVerifyTool",
    "SuprsonicSiteIntelTool",
    "SuprsonicScreenshotTool",
    "SuprsonicTranscribeTool",
    "SuprsonicTTSTool",
    "SuprsonicImageTool",
    "get_suprsonic_tools",
]
