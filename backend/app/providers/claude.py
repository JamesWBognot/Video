"""Claude: research, writing, storyboarding and visual review."""
import base64
import json
from pathlib import Path

import anthropic
from pydantic import BaseModel, ValidationError

from ..config import get_settings
from .base import AuthError, BadRequest, ContentRejected, Cost, ReasoningResult, TransientError

# USD per million tokens (input, output, cache read). Unknown models are priced as the most expensive entry.
PRICES = {
    "claude-opus-5-6": (4.0, 20.0, 0.20),
    "claude-sonnet-5-6": (2.0, 10.0, 0.10),
    "claude-fable-5-2": (8.0, 40.0, 0.20),
    "claude-haiku-5-5": (0.5, 2.5, 0.05),
}
SEARCH_USD = 0.01  # per web search


class Claude:
    id = "claude"

    def __init__(self, key: str):
        self.model = get_settings().claude_model
        self.client = anthropic.Anthropic(api_key=key, max_retries=3, timeout=600)

    def _cost(self, usages: list) -> Cost:
        pin, pout, pread = PRICES.get(self.model, max(PRICES.values()))
        usd = tokens = 0.0
        for u in usages:
            write = u.cache_creation_input_tokens or 0
            read = u.cache_read_input_tokens or 0
            searches = getattr(getattr(u, "server_tool_use", None), "web_search_requests", 0) or 0
            usd += (u.input_tokens * pin + write * pin * 1.25 + read * pread + u.output_tokens * pout) / 1e6
            usd += searches * SEARCH_USD
            tokens += u.input_tokens + write + read + u.output_tokens
        return Cost(usd, tokens, "tokens")

    def _send(self, **kw):
        # Streaming keeps long generations from hitting HTTP timeouts. A safety refusal is retried by the API on
        # its recommended fallback model.
        try:
            with self.client.beta.messages.stream(
                model=self.model, betas=["server-side-fallback-2026-07-01"], fallbacks="default", **kw
            ) as stream:
                msg = stream.get_final_message()
        except (anthropic.AuthenticationError, anthropic.PermissionDeniedError) as e:
            raise AuthError(f"Claude refused the API key: {e.message}", provider=self.id) from e
        except anthropic.RateLimitError as e:
            wait = e.response.headers.get("retry-after", "")
            raise TransientError("Claude rate limit reached", provider=self.id,
                                 retry_after=float(wait) if wait.isdigit() else None) from e
        except anthropic.APIConnectionError as e:
            raise TransientError("Could not reach Claude", provider=self.id) from e
        except anthropic.APIStatusError as e:
            if e.status_code >= 500:
                raise TransientError(f"Claude is unavailable ({e.status_code})", provider=self.id) from e
            raise BadRequest(f"Claude rejected the request: {e.message}", provider=self.id) from e
        if msg.stop_reason == "refusal":
            raise ContentRejected("Claude declined this topic. Try rephrasing the brief.", provider=self.id)
        return msg

    def structured[T: BaseModel](self, *, system: str, prompt: str, schema: type[T], images: list[Path] | None = None,
                                 effort: str = "medium") -> ReasoningResult[T]:
        content: list[dict] = [
            {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg",
                                         "data": base64.standard_b64encode(p.read_bytes()).decode()}}
            for p in images or []
        ]
        content.append({"type": "text", "text": prompt})
        usages, problem = [], ""
        for _ in range(2):  # a schema miss is a 200 that must be discarded; one resend can succeed
            msg = self._send(
                max_tokens=32000, system=system, messages=[{"role": "user", "content": content}],
                output_config={"effort": effort, "format": {"type": "json_schema", "schema": anthropic.transform_schema(schema)}},
            )
            usages.append(msg.usage)
            text = next((b.text for b in reversed(msg.content) if b.type == "text"), "")
            if msg.stop_reason == "end_turn":
                try:
                    return ReasoningResult(schema.model_validate_json(text), self._cost(usages), self.model)
                except ValidationError as e:
                    problem = f"invalid output: {e.error_count()} errors"
            else:
                problem = f"stopped early ({msg.stop_reason})"
        raise TransientError(f"Claude returned no usable {schema.__name__}: {problem}", provider=self.id)

    def research(self, *, system: str, prompt: str, max_searches: int = 8) -> ReasoningResult[str]:
        messages: list[dict] = [{"role": "user", "content": prompt}]
        tools = [{"type": "web_search_20260318", "name": "web_search", "max_uses": max_searches}]
        usages, sources, notes, container = [], {}, [], None
        for _ in range(6):
            kw = {"container": container} if container else {}
            msg = self._send(max_tokens=32000, system=system, messages=messages, tools=tools,
                             output_config={"effort": "medium"}, **kw)
            usages.append(msg.usage)
            for block in msg.content:
                if block.type == "web_search_tool_result" and isinstance(block.content, list):
                    sources.update({r.url: r.title for r in block.content if getattr(r, "url", None)})
                elif block.type == "text":
                    cited = sorted({c.url for c in block.citations or [] if getattr(c, "url", None)})
                    sources.update({c.url: getattr(c, "title", "") or c.url for c in block.citations or [] if getattr(c, "url", None)})
                    notes.append(block.text + (f" [sources: {json.dumps(cited)}]" if cited else ""))
            if msg.stop_reason != "pause_turn":
                break
            messages.append({"role": "assistant", "content": msg.content})
            container = getattr(getattr(msg, "container", None), "id", None) or container
        return ReasoningResult("".join(notes), self._cost(usages), self.model, {"sources": sources})

    def verify(self) -> str:
        """Free check: reads the configured model's record with this key."""
        try:
            m = self.client.models.retrieve(self.model)
        except (anthropic.AuthenticationError, anthropic.PermissionDeniedError) as e:
            raise AuthError(f"Claude refused the API key: {e.message}", provider=self.id) from e
        except anthropic.APIError as e:
            raise TransientError(f"Claude check failed: {e}", provider=self.id) from e
        return f"Key works. Using {m.display_name}."
