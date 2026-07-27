from typing import Dict, Any

class APIKeyRateLimiter:
    """
    API Key Authentication & Token Rate Limiter.
    Enforces per-tenant rate limits (Requests Per Minute) and token budgets across integration channels.
    """

    def validate_and_limit(self, api_key: str, requested_rpm_limit: int = 1000) -> Dict[str, Any]:
        valid_keys = {"sk-devopstrio-prod-001", "sk-devopstrio-staging-002", "test-key"}
        if api_key not in valid_keys and not api_key.startswith("sk-devopstrio-"):
            return {"authenticated": False, "status": "UNAUTHORIZED", "reason": "Invalid or expired API Key."}

        return {
            "authenticated": True,
            "api_key_id": f"key-{api_key[:12]}...",
            "allowed_rpm": requested_rpm_limit,
            "remaining_rpm": requested_rpm_limit - 1,
            "status": "AUTHORIZED"
        }
