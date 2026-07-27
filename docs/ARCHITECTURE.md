# AI Integration Platform Architecture

The **AI Integration Platform Control Plane** provides unified Multi-LLM API Gateway routing (OpenAI, Anthropic, Bedrock, Azure OpenAI), enterprise SaaS webhook middleware (Salesforce, SAP, ServiceNow, Workday), API Key authentication & token rate limiting, and automated JSON/XML payload-to-prompt transformation.

![AI Integration Platform Architecture](images/architecture_diagram.jpg)

## System Architecture & Workflow

```mermaid
flowchart TD
    Client[Enterprise Workloads / SaaS Applications] -->|1. Transmit Webhook / API Prompt Request| API[AI Integration REST API Gateway]
    
    subgraph Integration Core Middleware
        API --> Auth[API Key Authenticator & Token Rate Limiter]
        API --> Mapper[SaaS Payload & Prompt Mapper]
        API --> Adapter[Multi-LLM Provider Adapter]
        API --> Dispatcher[Outbound SaaS Response Dispatcher]
        
        Auth --> RequestPipeline[Standardized AI Processing Stream]
        Mapper --> RequestPipeline
        Adapter --> RequestPipeline
        Dispatcher --> RequestPipeline
    end

    Adapter --> Providers[OpenAI GPT-4o, Anthropic Claude 3.5, AWS Bedrock]
    Dispatcher --> EnterpriseSaaS[Salesforce, SAP, ServiceNow, Workday]
    
    API -->|2. Provision Gateway & Private Link| IaC[Terraform EKS Gateway & SaaS Bridge Modules]
```

## Component Breakdown

1. **AI Integration REST API Gateway (`src/api/server.py`)**
   - Exposes REST endpoints (`/healthz`, `/v1/integration/prompt`, `/v1/integration/saas-webhook`).

2. **Multi-LLM Provider Adapter (`src/adapters/provider_adapters.py`)**
   - Normalizes prompt parameters across frontier AI providers (OpenAI, Anthropic, AWS Bedrock, Azure OpenAI).

3. **Enterprise SaaS Payload Mapper (`src/middleware/payload_mapper.py`)**
   - Transforms incoming SaaS webhook events (Salesforce Opportunity, SAP Ledger, ServiceNow Ticket) into structured LLM prompts.

4. **Outbound SaaS Connector (`src/enterprise_connectors/saas_connector.py`)**
   - Dispatches AI enrichment results back into enterprise SaaS platforms via authenticated REST webhooks.

5. **API Key Authenticator & Rate Limiter (`src/security/apikey_rate_limiter.py`)**
   - Enforces per-tenant rate limits (RPM) and token budgets to prevent API key abuse and budget overrun.

6. **Infrastructure IaC (`terraform/`)**
   - `integration_gateway_cluster/`: Multi-AZ EKS worker node group (`c6i.xlarge`) for high-throughput gateway routing.
   - `saas_connector_bridge/`: AWS HTTP API Gateway module with CORS configuration for secure SaaS webhook ingress.
