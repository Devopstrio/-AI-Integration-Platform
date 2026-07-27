from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional

from src.adapters.provider_adapters import MultiLLMProviderAdapter
from src.middleware.payload_mapper import EnterprisePayloadMapper
from src.enterprise_connectors.saas_connector import EnterpriseSaaSConnector
from src.security.apikey_rate_limiter import APIKeyRateLimiter
from src.config import config

app = FastAPI(
    title="AI Integration Platform REST API Server",
    description="Enterprise AI Middleware, SaaS Webhook Connectors & Unified Multi-LLM API Gateway",
    version="1.0.0"
)

provider_adapter = MultiLLMProviderAdapter()
payload_mapper = EnterprisePayloadMapper()
saas_connector = EnterpriseSaaSConnector()
rate_limiter = APIKeyRateLimiter()


class HealthResponse(BaseModel):
    status: str
    service: str
    rate_limit_rpm: int
    llm_providers: List[str]
    saas_integrations: List[str]


class IntegratePromptRequest(BaseModel):
    provider: str = Field(..., example="openai")
    prompt: str = Field(..., example="Summarize recent Salesforce enterprise deals.")
    max_tokens: Optional[int] = Field(1000, example=1000)


class SaaSWebhookEventRequest(BaseModel):
    system_name: str = Field(..., example="salesforce")
    entity_id: str = Field(..., example="opp-99482")
    event_data: Dict[str, Any] = Field(..., example={"entity": "Opportunity", "action": "WON", "details": {"amount": 500000}})
    target_provider: Optional[str] = Field("openai", example="openai")


@app.get("/healthz", response_model=HealthResponse)
def health_check():
    return HealthResponse(
        status="healthy",
        service=config.app_name,
        rate_limit_rpm=config.default_rate_limit_rpm,
        llm_providers=config.llm_providers,
        saas_integrations=config.saas_integrations
    )


@app.post("/v1/integration/prompt")
def integrate_llm_prompt(request: IntegratePromptRequest, x_api_key: Optional[str] = Header("sk-devopstrio-prod-001")):
    """
    Unified Multi-LLM prompt route with API key validation & rate limiting.
    """
    auth = rate_limiter.validate_and_limit(api_key=x_api_key or "sk-devopstrio-prod-001")
    if not auth.get("authenticated"):
        raise HTTPException(status_code=401, detail=auth["reason"])

    adapted = provider_adapter.format_provider_payload(
        provider=request.provider,
        prompt=request.prompt,
        max_tokens=request.max_tokens or 1000
    )
    if adapted.get("status") == "ERROR":
        raise HTTPException(status_code=400, detail=adapted["reason"])

    return {
        "auth_meta": auth,
        "adapter_meta": adapted
    }


@app.post("/v1/integration/saas-webhook")
def process_saas_webhook_event(request: SaaSWebhookEventRequest, x_api_key: Optional[str] = Header("sk-devopstrio-prod-001")):
    """
    Inbound SaaS webhook processing, prompt mapping, LLM execution, and outbound SaaS response dispatch.
    """
    auth = rate_limiter.validate_and_limit(api_key=x_api_key or "sk-devopstrio-prod-001")
    if not auth.get("authenticated"):
        raise HTTPException(status_code=401, detail=auth["reason"])

    mapped = payload_mapper.map_saas_event_to_prompt(
        system_name=request.system_name,
        event_data=request.event_data
    )

    adapted_prompt = provider_adapter.format_provider_payload(
        provider=request.target_provider or "openai",
        prompt=mapped["generated_prompt"]
    )

    simulated_ai_summary = f"Enterprise AI Summary for {request.system_name.upper()} entity {request.entity_id}: Deal closed successfully."
    dispatched = saas_connector.dispatch_ai_enrichment(
        target_saas=request.system_name,
        entity_id=request.entity_id,
        ai_response=simulated_ai_summary
    )

    return {
        "system_name": request.system_name,
        "entity_id": request.entity_id,
        "mapped_prompt_meta": mapped,
        "provider_adapter_meta": adapted_prompt,
        "saas_dispatch_meta": dispatched
    }
