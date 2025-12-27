def classify_intent(question: str) -> str:
    q = question.lower()

    if "pending" in q and "order" in q:
        return "pending_orders"

    if "orders" in q and "country" in q:
        return "orders_by_country"

    if "revenue" in q or "sales" in q:
        return "revenue_by_month"

    return "rag"