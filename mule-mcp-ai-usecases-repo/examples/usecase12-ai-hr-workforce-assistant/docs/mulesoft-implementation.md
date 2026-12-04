# MuleSoft implementation guide

The XML is an illustrative scaffold. Validate connector versions, property resolution, error handling and listener configuration in the target Anypoint Studio and Mule runtime.

1. Define Experience APIs for employee self-service, manager workforce views and policy search.
2. Implement Process APIs that enforce role, employee relationship and purpose checks.
3. Connect System APIs to HRIS, LMS and approved policy repositories.
4. Apply OAuth 2.0/JWT validation, client application policies, rate limiting and threat protection in API Manager.
5. Filter fields at the API/service boundary based on authorization; never rely on prompt instructions to hide fields.
6. Add audit correlation IDs, data freshness metadata and retention controls.
7. Add MUnit, API contract, negative authorization and privacy tests.
8. Deploy to a non-production environment and complete HR/privacy/security review before production use.

Set `hr.service.host` and `hr.service.port` as environment properties. Never hard-code credentials.
