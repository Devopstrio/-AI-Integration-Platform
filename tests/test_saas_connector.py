from src.enterprise_connectors.saas_connector import EnterpriseSaaSConnector

def test_saas_connector():
    connector = EnterpriseSaaSConnector()
    res = connector.dispatch_ai_enrichment("salesforce", "opp-123", "AI Summary")
    assert res["status"] == "DISPATCHED_TO_SAAS"
    assert res["target_saas"] == "salesforce"
