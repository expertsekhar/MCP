"""Transport-neutral MCP-style facade; connect to an MCP SDK transport separately."""
from backend.app import list_tickets,get_ticket,customer_context,support_summary,support_exceptions
def list_tickets_tool(status=None,priority=None,customer_id=None): return list_tickets(status,priority,customer_id)
def get_ticket_tool(ticket_id): return get_ticket(ticket_id)
def get_customer_support_context_tool(customer_id): return customer_context(customer_id)
def get_support_summary_tool(): return support_summary()
def list_support_exceptions_tool(): return support_exceptions()
TOOLS={"list_tickets":list_tickets_tool,"get_ticket":get_ticket_tool,"get_customer_support_context":get_customer_support_context_tool,"get_support_summary":get_support_summary_tool,"list_support_exceptions":list_support_exceptions_tool}
