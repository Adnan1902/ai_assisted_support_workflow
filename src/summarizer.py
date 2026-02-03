def summarize_ticket(ticket_text: str) -> dict:
    """
    Generate a concise, structured summary of a support ticket.
    AI-assisted (logic-first, can be replaced with LLM later).
    """
    summary = {
        "core_issue": "",
        "affected_component": "",
        "urgency": "Normal"
    }

    text_lower = ticket_text.lower()

    if "not delivered" in text_lower or "delivery" in text_lower:
        summary["core_issue"] = "Order delivery delay"
        summary["affected_component"] = "Logistics / Delivery"

    elif "loan" in text_lower:
        summary["core_issue"] = "Loan status inquiry"
        summary["affected_component"] = "Loan Processing System"
    
    elif "login" in text_lower or "password" in text_lower:
        summary["core_issue"] = "User login failure"
        summary["affected_component"] = "Authentication Service"
    
    else:
        summary["core_issue"] = "General Support inquiry"
        summary["affected_component"] ="Unknown"

    if "urgent" in text_lower or "immediately" in text_lower:
        summary["urgency"] = "High"

    return summary

