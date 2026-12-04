"""Transport-neutral MCP-style tool facade."""
from backend.app import list_orders,get_order,get_order_status,get_shipment_tracking,get_order_summary
TOOLS={"list_orders":list_orders,"get_order":get_order,"get_order_status":get_order_status,"get_shipment_tracking":get_shipment_tracking,"get_order_summary":get_order_summary}
