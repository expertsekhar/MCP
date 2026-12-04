"""Transport-neutral MCP-style tool facade."""
from backend.app import list_accounts,get_account,list_opportunities,get_opportunity,get_sales_forecast,get_marketing_campaigns
TOOLS={
 "list_accounts":list_accounts,
 "get_account_details":get_account,
 "list_opportunities":list_opportunities,
 "get_opportunity":get_opportunity,
 "get_sales_forecast":get_sales_forecast,
 "get_marketing_campaigns":get_marketing_campaigns,
}
