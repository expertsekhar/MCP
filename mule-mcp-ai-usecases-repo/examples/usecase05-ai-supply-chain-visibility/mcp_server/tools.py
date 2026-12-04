"""Transport-neutral MCP-style tool facade."""
from backend.app import list_suppliers,get_supplier,get_inventory,list_shipments,get_shipment,list_purchase_orders,get_supply_chain_exceptions
TOOLS={"list_suppliers":list_suppliers,"get_supplier":get_supplier,"get_inventory":get_inventory,"list_shipments":list_shipments,"get_shipment":get_shipment,"list_purchase_orders":list_purchase_orders,"get_supply_chain_exceptions":get_supply_chain_exceptions}
