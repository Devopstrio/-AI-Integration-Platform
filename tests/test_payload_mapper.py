from src.middleware.payload_mapper import EnterprisePayloadMapper

def test_payload_mapper():
    mapper = EnterprisePayloadMapper()
    res = mapper.map_saas_event_to_prompt("salesforce", {"entity": "Opportunity", "action": "CLOSED_WON"})
    assert res["status"] == "MAPPED"
    assert "SALESFORCE" in res["generated_prompt"]
