"""LLM provider adapters (Anthropic Messages API, OpenAI-compatible chat completions). Keys come from env only."""
import httpx

from .config import settings


class AINotConfigured(Exception):
    pass


class AIProviderError(Exception):
    pass


def _cost(tin: int, tout: int) -> int:
    return (tin * settings.ai_input_micro_usd_per_mtok + tout * settings.ai_output_micro_usd_per_mtok) // 1_000_000


class AnthropicProvider:
    name = "anthropic"

    def __init__(self, client: httpx.Client | None = None):
        if not settings.ai_api_key:
            raise AINotConfigured("AMW_AI_API_KEY not set")
        self.client = client or httpx.Client(timeout=60)

    def complete(self, prompt: str, max_tokens: int = 1024, system: str = "") -> tuple[str, int]:
        r = self.client.post("https://api.anthropic.com/v1/messages", headers={
            "x-api-key": settings.ai_api_key, "anthropic-version": "2023-06-01", "content-type": "application/json"},
            json={"model": settings.ai_model, "max_tokens": max_tokens, "system": system,
                  "messages": [{"role": "user", "content": prompt}]})
        if r.status_code >= 400:
            raise AIProviderError(f"{r.status_code}")
        d = r.json()
        text = "".join(b.get("text", "") for b in d.get("content", []) if b.get("type") == "text")
        u = d.get("usage", {})
        return text, _cost(u.get("input_tokens", 0), u.get("output_tokens", 0))


class OpenAICompatibleProvider:
    name = "openai_compatible"

    def __init__(self, client: httpx.Client | None = None):
        if not settings.ai_api_key or not settings.ai_base_url:
            raise AINotConfigured("AMW_AI_API_KEY / AMW_AI_BASE_URL not set")
        self.client = client or httpx.Client(timeout=60)

    def complete(self, prompt: str, max_tokens: int = 1024, system: str = "") -> tuple[str, int]:
        msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
        r = self.client.post(settings.ai_base_url.rstrip("/") + "/chat/completions", headers={"Authorization": f"Bearer {settings.ai_api_key}"},
                             json={"model": settings.ai_model, "max_tokens": max_tokens, "messages": msgs})
        if r.status_code >= 400:
            raise AIProviderError(f"{r.status_code}")
        d = r.json()
        u = d.get("usage", {})
        return d["choices"][0]["message"]["content"], _cost(u.get("prompt_tokens", 0), u.get("completion_tokens", 0))


_override = None


def set_provider(p):  # tests
    global _override
    _override = p


def get_llm():
    if _override is not None:
        return _override
    if settings.ai_provider == "anthropic":
        return AnthropicProvider()
    if settings.ai_provider == "openai_compatible":
        return OpenAICompatibleProvider()
    raise AINotConfigured("no AI provider configured (AMW_AI_PROVIDER)")
