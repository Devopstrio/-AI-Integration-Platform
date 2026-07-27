from src.security.apikey_rate_limiter import APIKeyRateLimiter

def test_rate_limiter_valid():
    limiter = APIKeyRateLimiter()
    res = limiter.validate_and_limit("sk-devopstrio-prod-001")
    assert res["authenticated"] is True
    assert res["status"] == "AUTHORIZED"

def test_rate_limiter_invalid():
    limiter = APIKeyRateLimiter()
    res = limiter.validate_and_limit("invalid_key")
    assert res["authenticated"] is False
    assert res["status"] == "UNAUTHORIZED"
