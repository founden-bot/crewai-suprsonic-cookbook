"""Shared Suprsonic client helpers for crewai-suprsonic."""
from __future__ import annotations

import json
import os
from importlib.metadata import PackageNotFoundError, version
from typing import Any

from suprsonic import AsyncSuprsonic, Suprsonic, SuprsonicResult

try:
    _VERSION = version("crewai-suprsonic")
except PackageNotFoundError:
    _VERSION = "0.1.0"

CLIENT_NAME = f"crewai-suprsonic/{_VERSION}"
DEFAULT_BASE_URL = "https://suprsonic.ai"


def resolve_api_key(api_key: str | None = None) -> str:
    key = (api_key if api_key is not None else os.getenv("SUPRSONIC_API_KEY", "")).strip()
    if not key:
        raise ValueError(
            "Pass api_key='omk_...' or set SUPRSONIC_API_KEY. "
            "Get a free key (25 credits, no card) at "
            "https://suprsonic.ai/get-api-key?utm_source=pypi&utm_medium=crewai"
        )
    return key


def format_result(result: SuprsonicResult) -> str:
    if not result.success or result.data is None:
        err = result.error if isinstance(result.error, dict) else {"detail": str(result.error or "Request failed")}
        return json.dumps(
            {"ok": False, "error": err, "request_id": result.request_id, "credits_used": 0},
            ensure_ascii=False,
        )
    return json.dumps(
        {"ok": True, "data": result.data, "request_id": result.request_id, "credits_used": result.credits_used},
        ensure_ascii=False,
    )


def format_dict(result: SuprsonicResult) -> dict[str, Any]:
    if not result.success or result.data is None:
        err = result.error if isinstance(result.error, dict) else {"detail": str(result.error or "Request failed")}
        return {"status": "error", "error": err, "request_id": result.request_id, "credits_used": 0}
    return {"status": "success", "data": result.data, "request_id": result.request_id, "credits_used": result.credits_used}


class SuprsonicToolkitCore:
    """Thin sync/async runner for all 11 core Suprsonic capabilities."""

    def __init__(self, api_key: str | None = None, base_url: str = DEFAULT_BASE_URL) -> None:
        self.api_key = resolve_api_key(api_key)
        self.base_url = base_url

    def _client(self) -> Suprsonic:
        return Suprsonic(self.api_key, base_url=self.base_url, client_name=CLIENT_NAME)

    def _async_client(self) -> AsyncSuprsonic:
        return AsyncSuprsonic(self.api_key, base_url=self.base_url, client_name=CLIENT_NAME)

    def search(self, query: str, mode: str = "serp", vertical: str = "web", num_results: int = 5, country: str = "us") -> SuprsonicResult:
        with self._client() as c:
            return c.search(query=query, mode=mode, vertical=vertical, num_results=num_results, country=country)

    def scrape(self, url: str, mode: str = "fast", output: str = "markdown") -> SuprsonicResult:
        with self._client() as c:
            return c.scrape(url=url, mode=mode, output=output)

    def research(self, query: str, depth: str = "standard", max_sources: int = 10) -> SuprsonicResult:
        with self._client() as c:
            return c.research(query=query, depth=depth, max_sources=max_sources)

    def enrich_company(self, domain: str) -> SuprsonicResult:
        with self._client() as c:
            return c.companies(domain=domain)

    def find_email(self, first_name: str, last_name: str, domain: str) -> SuprsonicResult:
        with self._client() as c:
            return c.emails(first_name=first_name, last_name=last_name, domain=domain)

    def verify_email(self, email: str) -> SuprsonicResult:
        with self._client() as c:
            return c.verify_email(email=email)

    def site_intel(self, domain: str, mode: str = "overview") -> SuprsonicResult:
        with self._client() as c:
            return c.site_intel(domain=domain, mode=mode)

    def screenshot(self, url: str, full_page: bool = False) -> SuprsonicResult:
        with self._client() as c:
            return c.screenshot(url=url, full_page=full_page)

    def transcribe(self, audio_url: str, language: str = "en", speaker_labels: bool = True) -> SuprsonicResult:
        with self._client() as c:
            return c.transcribe(audio_url=audio_url, language=language, speaker_labels=speaker_labels)

    def tts(self, text: str, voice_model: str | None = None, encoding: str = "mp3") -> SuprsonicResult:
        with self._client() as c:
            return c.tts(text=text, voice_model=voice_model, encoding=encoding)

    def generate_image(self, prompt: str, aspect_ratio: str = "1:1") -> SuprsonicResult:
        with self._client() as c:
            return c.generate_image(prompt=prompt, aspect_ratio=aspect_ratio)

    async def asearch(self, query: str, mode: str = "serp", vertical: str = "web", num_results: int = 5, country: str = "us") -> SuprsonicResult:
        async with self._async_client() as c:
            return await c.search(query=query, mode=mode, vertical=vertical, num_results=num_results, country=country)

    async def ascrape(self, url: str, mode: str = "fast", output: str = "markdown") -> SuprsonicResult:
        async with self._async_client() as c:
            return await c.scrape(url=url, mode=mode, output=output)

    async def aresearch(self, query: str, depth: str = "standard", max_sources: int = 10) -> SuprsonicResult:
        async with self._async_client() as c:
            return await c.research(query=query, depth=depth, max_sources=max_sources)

    async def aenrich_company(self, domain: str) -> SuprsonicResult:
        async with self._async_client() as c:
            return await c.companies(domain=domain)

    async def afind_email(self, first_name: str, last_name: str, domain: str) -> SuprsonicResult:
        async with self._async_client() as c:
            return await c.emails(first_name=first_name, last_name=last_name, domain=domain)

    async def averify_email(self, email: str) -> SuprsonicResult:
        async with self._async_client() as c:
            return await c.verify_email(email=email)

    async def asite_intel(self, domain: str, mode: str = "overview") -> SuprsonicResult:
        async with self._async_client() as c:
            return await c.site_intel(domain=domain, mode=mode)

    async def ascreenshot(self, url: str, full_page: bool = False) -> SuprsonicResult:
        async with self._async_client() as c:
            return await c.screenshot(url=url, full_page=full_page)

    async def atranscribe(self, audio_url: str, language: str = "en", speaker_labels: bool = True) -> SuprsonicResult:
        async with self._async_client() as c:
            return await c.transcribe(audio_url=audio_url, language=language, speaker_labels=speaker_labels)

    async def atts(self, text: str, voice_model: str | None = None, encoding: str = "mp3") -> SuprsonicResult:
        async with self._async_client() as c:
            return await c.tts(text=text, voice_model=voice_model, encoding=encoding)

    async def agenerate_image(self, prompt: str, aspect_ratio: str = "1:1") -> SuprsonicResult:
        async with self._async_client() as c:
            return await c.generate_image(prompt=prompt, aspect_ratio=aspect_ratio)
