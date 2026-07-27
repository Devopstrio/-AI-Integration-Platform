<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90" alt="Devopstrio Logo" />

# AI Integration Platform

### Enterprise AI Middleware, SaaS Webhook Connectors & Unified Multi-LLM API Gateway

**Multi-LLM Provider Adapters • Salesforce/SAP/ServiceNow Connectors • API Key Rate Limiter • Payload Prompt Mapper** 

[![AI Integration Platform](https://img.shields.io/badge/Platform-AI_Integration_Platform-7B42F6?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![Multi LLM](https://img.shields.io/badge/Gateway-Multi_LLM_OpenAI_Bedrock-0A66C2?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![Infrastructure](https://img.shields.io/badge/IaC-Terraform_EKS_APIGateway-623CE4?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![SaaS Webhooks](https://img.shields.io/badge/Connectors-Salesforce_SAP_ServiceNow-success?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)

</div>

---

## 🏛️ Strategic Executive Overview & Integration Architecture Vision

**AI Integration Platform** is an enterprise middleware control plane designed to bridge legacy enterprise SaaS systems (Salesforce, SAP, ServiceNow, Workday, Jira) with frontier Large Language Model providers (OpenAI, Anthropic, AWS Bedrock, Azure OpenAI).

Integrating generative AI into corporate workflows requires complex protocol translation, authentication, rate limiting, and event-driven webhook dispatch. This repository delivers **Multi-LLM Unified API Gateway Routing**, **Enterprise JSON/XML Payload-to-Prompt Mapping**, **Bi-Directional SaaS Webhook Middleware**, and **API Key Rate Limiting**.

![AI Integration Platform Architecture](docs/images/architecture_diagram.jpg)

---

## 🔄 End-to-End Integration Processing Workflow

```mermaid
flowchart TD
    A[Enterprise Workloads / SaaS Applications] -->|1. Transmit Webhook / API Prompt Request| B[AI Integration REST API Gateway]
    
    subgraph Integration Core Middleware
        B --> C[API Key Authenticator & Token Rate Limiter]
        B --> D[SaaS Payload & Prompt Mapper]
        B --> E[Multi-LLM Provider Adapter]
        B --> F[Outbound SaaS Response Dispatcher]
        
        C --> G[Standardized AI Processing Stream]
        D --> G
        E --> G
        F --> G
    end

    E --> H[OpenAI GPT-4o, Anthropic Claude 3.5, AWS Bedrock]
    F --> I[Salesforce, SAP, ServiceNow, Workday]
    
    B -->|2. Provision Gateway & Private Link| J[Terraform EKS Gateway & SaaS Bridge Modules]
```

---

## 💎 Core Capabilities & Deep Feature Analysis

### 1. 🔌 Multi-LLM Provider Adapters (`src/adapters/`)
* **Unified API Gateway**: Abstracts multi-cloud LLM provider differences (OpenAI, Anthropic, Bedrock, Azure OpenAI) into a single standardized request specification.

### 2. 🔀 SaaS Payload & Prompt Transformation Middleware (`src/middleware/`)
* **Context Mapping**: Automatically converts raw enterprise webhook payloads (e.g. Salesforce deal updates or ServiceNow incidents) into context-rich LLM prompts.

### 3. 🌐 Enterprise SaaS Connectors (`src/enterprise_connectors/`)
* **Bi-Directional Dispatch**: Dispatches AI summary and enrichment payloads directly back to Salesforce, SAP, ServiceNow, Workday, and Jira via REST webhooks.

### 4. 🔑 API Key Authentication & Rate Limiting (`src/security/`)
* **Zero-Trust Security**: Enforces per-tenant rate limiting (Requests Per Minute) and API key validation to protect backend LLM endpoints from budget overruns.

---

## 📂 Repository Directory & Component Structure

```
ai-integration-platform/
├── .github/
│   └── workflows/
│       └── ci.yml               # Automated CI pipeline
├── docs/
│   ├── ARCHITECTURE.md          # Comprehensive architectural specification
│   ├── deployment-guide.md      # Step-by-step deployment guide
│   └── images/
│       └── architecture_diagram.jpg # High-resolution architecture visual
├── src/
│   ├── config.py                # Service settings & rate limits
│   ├── adapters/
│   │   └── provider_adapters.py # Multi-LLM provider payload adapter
│   ├── middleware/
│   │   └── payload_mapper.py    # Enterprise SaaS JSON/XML payload prompt mapper
│   ├── enterprise_connectors/
│   │   └── saas_connector.py    # Salesforce, SAP, ServiceNow webhook connector
│   ├── security/
│   │   └── apikey_rate_limiter.py # API Key authentication & rate limiter
│   └── api/
│       └── server.py            # AI Integration FastAPI Gateway
├── terraform/
│   ├── integration_gateway_cluster/
│   │   ├── main.tf              # High-availability EKS gateway cluster module
│   │   ├── variables.tf         # Module variables
│   │   └── outputs.tf           # Module outputs
│   └── saas_connector_bridge/
│       ├── main.tf              # HTTP API Gateway SaaS connector bridge module
│       ├── variables.tf         # Module variables
│       └── outputs.tf           # Module outputs
├── tests/
│   ├── test_provider_adapters.py # Provider adapter unit tests
│   ├── test_payload_mapper.py   # Payload mapper unit tests
│   ├── test_saas_connector.py   # SaaS connector unit tests
│   ├── test_apikey_rate_limiter.py # Rate limiter unit tests
│   └── test_api_server.py       # API server integration tests
├── Dockerfile                   # Production container definition
├── docker-compose.yml           # Container orchestration definition
├── requirements.txt             # Python dependencies
├── pytest.ini                   # Pytest environment config
└── README.md                    # Project documentation
```

---

## 📊 Integration Architecture Matrix

| Capability | Legacy Ad-Hoc Scripts | AI Integration Platform |
| :--- | :---: | :---: |
| **LLM Provider Switching** | Hardcoded API Calls | ✅ **Unified Provider Adapters** |
| **SaaS Integration** | Custom Per-App Glue Code | ✅ **Bi-Directional Webhook Middleware** |
| **Payload Mapping** | Manual Field Parsing | ✅ **Automated Event-to-Prompt Mapper** |
| **Rate Limiting** | None | ✅ **Token-Aware API Key Limiter** |
| **Infrastructure** | Manual VM Deployment | ✅ **Terraform EKS & API Gateway IaC** |

---

## 🚀 Quick Start & Deployment Guide

### 1. Local Installation

```bash
# Clone repository
git clone https://github.com/Devopstrio/-AI-Integration-Platform.git
cd -AI-Integration-Platform

# Install dependencies
pip install -r requirements.txt
```

### 2. Running the AI Integration Gateway Server

```bash
uvicorn src.api.server:app --host 0.0.0.0 --port 8000
```

### 3. Execute Unified Prompt Integration

```bash
curl -X POST "http://localhost:8000/v1/integration/prompt" \
     -H "Content-Type: application/json" \
     -H "x-api-key: sk-devopstrio-prod-001" \
     -d '{
       "provider": "openai",
       "prompt": "Summarize recent Salesforce enterprise deals.",
       "max_tokens": 1000
     }'
```

### 4. Process SaaS Webhook Event

```bash
curl -X POST "http://localhost:8000/v1/integration/saas-webhook" \
     -H "Content-Type: application/json" \
     -H "x-api-key: sk-devopstrio-prod-001" \
     -d '{
       "system_name": "salesforce",
       "entity_id": "opp-99482",
       "event_data": {"entity": "Opportunity", "action": "WON", "details": {"amount": 500000}},
       "target_provider": "openai"
     }'
```

### 5. Running Automated Test Suite

```bash
pytest -v tests/
```

<div align="center">

<sub>&copy; 2026 Devopstrio &mdash; Engineering Uninterrupted Global Workforce Productivity.</sub>

</div>
