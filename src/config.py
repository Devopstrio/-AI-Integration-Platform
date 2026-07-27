import os
from pydantic import BaseModel, Field
from typing import List

class AIIntegrationConfig(BaseModel):
    """
    Central Configuration for AI Integration Platform.
    Configures supported LLM providers, rate limits, SaaS integration webhooks, and security policies.
    """
    app_name: str = Field("AI Integration Platform Control Plane", description="Integration Platform Application Name")
    environment: str = Field(default_factory=lambda: os.getenv("ENVIRONMENT", "production"))
    debug: bool = Field(default_factory=lambda: os.getenv("DEBUG", "false").lower() == "true")
    
    # Rate Limiting & Gateway Hyperparameters
    default_rate_limit_rpm: int = Field(1000, description="Default requests per minute limit per API key")
    max_payload_bytes: int = Field(10485760, description="Maximum HTTP payload size (10MB)")
    enable_webhook_dispatch: bool = Field(True, description="Automatically dispatch webhooks to SaaS platforms")
    
    # Supported Providers & SaaS Integrations
    llm_providers: List[str] = Field(["openai", "anthropic", "bedrock", "azure_openai", "vllm"])
    saas_integrations: List[str] = Field(["salesforce", "sap", "servicenow", "workday", "jira"])

config = AIIntegrationConfig()
