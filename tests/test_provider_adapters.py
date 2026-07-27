from src.adapters.provider_adapters import MultiLLMProviderAdapter

def test_provider_adapter_openai():
    adapter = MultiLLMProviderAdapter()
    res = adapter.format_provider_payload("openai", "Test prompt")
    assert res["status"] == "PAYLOAD_ADAPTED"
    assert res["target_model"] == "gpt-4o"

def test_provider_adapter_invalid():
    adapter = MultiLLMProviderAdapter()
    res = adapter.format_provider_payload("invalid_provider", "Test prompt")
    assert res["status"] == "ERROR"
