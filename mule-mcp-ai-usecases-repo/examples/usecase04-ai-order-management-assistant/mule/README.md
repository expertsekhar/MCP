# MuleSoft implementation guidance

- Experience API: order list, detail, status, tracking and summary resources.
- Process API: orchestrate OMS/ERP order retrieval and carrier tracking lookup.
- System APIs: encapsulate ERP/OMS and logistics provider contracts.

Use OAuth/JWT, customer-level authorization, correlation IDs, structured error mapping, bounded retries and audit logging. Keep operations read-only. The XML file is a minimal illustrative listener scaffold; validate APIKit/connector configuration and policies in the target Anypoint Studio and Mule runtime before deployment.
