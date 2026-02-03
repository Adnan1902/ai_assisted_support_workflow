def summarize_ticket(ticket_text: str) -> dict:
    """
    AI-assisted ticket summarization (simulated).
    Output is recommendation-only and deterministic.
    """
    
    text = ticket_text.lower()

    if "order" in text or "delivery" in text:
        return {
            "core_issues": "Order delivery delay",
            "afffected_components": "Logistics / Delivery",
            "urgency": "Normal",
            "confidence": "Medium"
        }

    if "loan" in text or "status" in text:
        return {
            "core_issues": "Loan status inquiry",
            "afffected_components": "Loan Processing System",
            "urgency": "Normal",
            "confidence": "High"
        }

    if "login" in text or "password" in text:
        return {
            "core_issues": "User login failure",
            "afffected_components": "Authentication Service",
            "urgency": "High",
            "confidence": "High"
        }

    return {
        "core_issue": "Unclear issue",
        "affected_component": "Unknown",
        "urgency": "Normal",
        "confidence": "Low"
    }