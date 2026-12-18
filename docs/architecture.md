# TechCARE Platform Architecture

## Principles
1. Start with standard Frappe and ERPNext features before writing custom code.
2. Separate each customer's data and permissions. Never expose one customer's records to another.
3. Keep financial records auditable; avoid silent edits to posted transactions.
4. Use role-based permissions and least privilege.
5. Keep credentials and API secrets in server-side environment/configuration, never in browser JavaScript or public repositories.
6. Treat M-Pesa Daraja and KRA eTIMS as later integrations requiring sandbox testing, credentials and compliance review.

## Proposed applications
- ERPNext: accounting, sales, purchases, stock, invoicing and POS.
- Frappe Education: evaluate for admissions, student records, attendance and academic workflows.
- TechCARE Platform: customer onboarding, tenant setup guidance, SACCO/Chama extensions and Kenyan localization.

## Multi-customer model
For the initial pilot, use a separate Frappe site per customer where feasible. This provides a clearer isolation boundary than sharing a single site with loosely separated records. Automating provisioning is a later milestone and requires secure hosting and operational controls.

## Integration with WordPress
The existing WordPress website remains the public storefront. Initially, use ordinary links to a deployed customer portal and demo environment. For later API integration, route requests through a server-side service and never publish Frappe API secrets in WordPress page source.
