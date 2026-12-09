from openai import OpenAI

from agent_platform.config import settings
from agent_platform.telemetry import get_tracer


class PrivacyRoutingError(ValueError):
    """Raised when sensitive data is routed to a non-local model."""


def get_llm_client() -> OpenAI:
    return OpenAI(
        api_key=settings.litellm_master_key,
        base_url=settings.litellm_base_url,
        timeout=60.0,
    )


def enforce_data_classification(model: str, sensitive: bool) -> None:
    """Enforce the zero-cost privacy rule: sensitive data must NEVER leave localhost."""
    if sensitive and not model.startswith("local/"):
        raise PrivacyRoutingError(
            f"Blocked routing sensitive payload to '{model}'. "
            "Sensitive data must use a 'local/*' model alias."
        )


def chat_completion(
    prompt: str,
    model: str = "local/chat",
    sensitive: bool = True,
    max_tokens: int = 256,
) -> str:
    enforce_data_classification(model=model, sensitive=sensitive)
    tracer = get_tracer()
    client = get_llm_client()
    with tracer.start_as_current_span("gen_ai.chat") as span:
        span.set_attribute("gen_ai.request.model", model)
        span.set_attribute("platform.sensitive", sensitive)
        resp = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
        )
        msg = resp.choices[0].message
        content = msg.content or getattr(msg, "reasoning_content", None) or ""
        if resp.usage:
            span.set_attribute("gen_ai.usage.input_tokens", resp.usage.prompt_tokens)
            span.set_attribute("gen_ai.usage.output_tokens", resp.usage.completion_tokens)
        return content


def create_embedding(text: str, model: str = "local/embed") -> list[float]:
    enforce_data_classification(model=model, sensitive=True)
    tracer = get_tracer()
    client = get_llm_client()
    with tracer.start_as_current_span("gen_ai.embeddings") as span:
        span.set_attribute("gen_ai.request.model", model)
        resp = client.embeddings.create(model=model, input=text)
        return list(resp.data[0].embedding)
