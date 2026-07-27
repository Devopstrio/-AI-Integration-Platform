from typing import Dict, Any, List

class MultiLLMProviderAdapter:
    """
    Unified Multi-LLM API Gateway Adapter.
    Translates standardized enterprise prompt requests into native API payloads for OpenAI, Anthropic, Bedrock, and Azure OpenAI.
    """

    def format_provider_payload(self, provider: str, prompt: str, max_tokens: int = 1000) -> Dict[str, Any]:
        valid_providers = ["openai", "anthropic", "bedrock", "azure_openai", "vllm"]
        if provider.lower() not in valid_providers:
            return {"status": "ERROR", "reason": f"Unsupported LLM provider '{provider}'."}

        if provider.lower() == "openai":
            payload = {"model": "gpt-4o", "messages": [{"role": "user", "content": prompt}], "max_tokens": max_tokens}
        elif provider.lower() == "anthropic":
            payload = {"model": "claude-3-5-sonnet", "messages": [{"role": "user", "content": prompt}], "max_tokens": max_tokens}
        else:
            payload = {"model": f"default-{provider}", "prompt": prompt, "max_tokens": max_tokens}

        return {
            "provider": provider.lower(),
            "target_model": payload.get("model"),
            "formatted_payload": payload,
            "status": "PAYLOAD_ADAPTED"
        }
