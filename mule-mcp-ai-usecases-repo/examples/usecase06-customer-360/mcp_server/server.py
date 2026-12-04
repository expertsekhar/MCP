"""SDK-neutral MCP tool facade. Adapt to the MCP SDK/transport used by your deployment."""
from backend.app import CUSTOMERS

TOOLS = [
    {"name": "list_customers", "description": "List customers and basic health indicators",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "get_entity_details", "description": "Retrieve a consolidated customer profile",
     "inputSchema": {"type": "object", "properties": {"entityId": {"type": "string"}},
                     "required": ["entityId"]}},
    {"name": "get_customer_insights", "description": "Retrieve customer 360 metrics and risk flags",
     "inputSchema": {"type": "object", "properties": {"customerId": {"type": "string"}},
                     "required": ["customerId"]}}
]

def _find(customer_id):
    customer = next((c for c in CUSTOMERS if c["id"] == customer_id), None)
    if customer is None:
        raise ValueError("Customer not found")
    return customer

def dispatch(name, args):
    if name == "list_customers":
        return [{"id": c["id"], "name": c["name"], "health_score": c["crm"]["health_score"]}
                for c in CUSTOMERS]
    if name == "get_entity_details":
        return _find(args.get("entityId"))
    if name == "get_customer_insights":
        c = _find(args.get("customerId"))
        return {
            "customer_id": c["id"], "name": c["name"],
            "health_score": c["crm"]["health_score"],
            "opportunity_value": sum(o["amount"] for o in c["crm"]["open_opportunities"]),
            "open_tickets": c["support"]["open_tickets"],
            "outstanding": c["billing"]["outstanding"], "overdue": c["billing"]["overdue"]
        }
    raise ValueError("Unknown tool")
