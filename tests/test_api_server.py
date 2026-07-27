from fastapi.testclient import TestClient
from src.api.server import app

client = TestClient(app)

def test_healthz():
    res = client.get("/healthz")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"

def test_integrate_prompt():
    payload = {"provider": "openai", "prompt": "Summarize deal"}
    headers = {"x-api-key": "sk-devopstrio-prod-001"}
    res = client.post("/v1/integration/prompt", json=payload, headers=headers)
    assert res.status_code == 200
    data = res.json()
    assert data["adapter_meta"]["status"] == "PAYLOAD_ADAPTED"

def test_saas_webhook():
    payload = {
        "system_name": "salesforce",
        "entity_id": "opp-99",
        "event_data": {"entity": "Opportunity", "action": "WON"},
        "target_provider": "openai"
    }
    headers = {"x-api-key": "sk-devopstrio-prod-001"}
    res = client.post("/v1/integration/saas-webhook", json=payload, headers=headers)
    assert res.status_code == 200
    data = res.json()
    assert data["saas_dispatch_meta"]["status"] == "DISPATCHED_TO_SAAS"
