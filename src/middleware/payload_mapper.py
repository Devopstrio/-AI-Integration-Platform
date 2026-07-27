from typing import Dict, Any, List

class EnterprisePayloadMapper:
    """
    JSON/XML Payload & Prompt Transformation Middleware.
    Maps incoming enterprise SaaS webhook events (e.g., Salesforce Opportunity Updated) into structured LLM prompts.
    """

    def map_saas_event_to_prompt(self, system_name: str, event_data: Dict[str, Any]) -> Dict[str, Any]:
        entity_name = event_data.get("entity", "Unknown Entity")
        action = event_data.get("action", "MUTATED")
        details = event_data.get("details", {})

        prompt = (
            f"SYSTEM: Summarize enterprise SaaS event.\n"
            f"SOURCE SYSTEM: {system_name.upper()}\n"
            f"ACTION: {action}\n"
            f"ENTITY: {entity_name}\n"
            f"DETAILS: {details}\n"
            f"TASK: Generate executive summary and recommended follow-up actions."
        )

        return {
            "source_system": system_name.lower(),
            "event_action": action,
            "generated_prompt": prompt,
            "prompt_tokens": len(prompt.split()),
            "status": "MAPPED"
        }
