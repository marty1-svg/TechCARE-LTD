# TechCARE Platform Architecture

## Product structure
A single Odoo Community deployment serves multiple TechCARE customer organisations. Each customer receives access only to their own company data. TechCARE platform administrators can support tenants under audited, restricted permissions.

## Shared foundation
Odoo Community apps provide the base for contacts, users, sales, invoicing/accounting, inventory and point of sale where installed and configured. TechCARE addons add industry-specific workflows without forking Odoo.

## Addon boundaries
- **Core:** client organisation registry, onboarding state, shared configuration and support metadata.
- **School:** academic years, classes, learners, guardians, enrolment, attendance, fee schedules and statements.
- **SACCO/Chama:** members, savings accounts, contributions, loan products, loan applications, disbursement, repayment schedules and member statements.
- **Retail:** shop configuration, stock workflows, POS extensions, cash-up and eTIMS hand-off.
- **Kenya integrations:** M-Pesa Daraja callback handling, KRA eTIMS adapter, SMS and email adapters.

## Tenant isolation
Every tenant-owned model must include a required `company_id`. Access rules must constrain records to the active companies available to the user. Multi-company access is granted deliberately, not by default. Automated tests must verify that a user from Tenant A cannot read or modify Tenant B records.

## Financial integrity
Posted accounting entries are authoritative. Operational modules must create auditable accounting documents through Odoo's accounting APIs; they must not write directly to journal-item tables or silently alter posted entries.

## Integrations
External integrations use isolated adapter services and idempotent event processing. Credentials are environment secrets, never source files. Webhook endpoints must validate signatures where supported, reject replayed events, log safe metadata and avoid logging secrets or full payment credentials.

## Delivery sequence
1. Core addon, tenant boundaries and automated tests.
2. School, SACCO and retail data models and workflows.
3. Accounting, invoicing, inventory and POS configuration.
4. Kenyan localisation and eTIMS compatibility assessment.
5. M-Pesa sandbox integration, then controlled production pilot.
6. SMS/email, customer portal, backups, monitoring and production hardening.
