"""Transport-neutral MCP-style tool facade."""
from backend.app import list_leads,get_lead,qualify_lead,get_campaign_engagement,search_enrichment
TOOLS={"list_leads":list_leads,"get_lead":get_lead,"qualify_lead":qualify_lead,"get_campaign_engagement":get_campaign_engagement,"search_enrichment":search_enrichment}
