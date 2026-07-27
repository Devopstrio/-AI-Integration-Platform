# Deployment Guide: AI Integration Platform

This guide covers deployment procedures for the AI Integration Platform control plane, EKS gateway cluster, and HTTP API Gateway SaaS connector bridge.

## 1. Local Development Setup

```bash
# Clone repository
git clone https://github.com/Devopstrio/-AI-Integration-Platform.git
cd -AI-Integration-Platform

# Create Python virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run pytest test suite
python -m pytest -v tests/

# Launch AI Integration API Server
uvicorn src.api.server:app --reload --host 0.0.0.0 --port 8000
```

## 2. Docker Container Deployment

```bash
# Build and run API server stack
docker-compose up -d --build

# Verify server health status
curl http://localhost:8000/healthz
```

## 3. Terraform Gateway & SaaS Connector Bridge Provisioning

```bash
# Deploy EKS Integration Gateway Cluster
cd terraform/integration_gateway_cluster
terraform init && terraform apply -auto-approve

# Deploy HTTP API Gateway SaaS Connector Bridge
cd ../saas_connector_bridge
terraform init && terraform apply -auto-approve
```
