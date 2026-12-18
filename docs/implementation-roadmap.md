# Implementation Roadmap

## Stage 0 — Foundation
- [x] Create project repository and development branch.
- [x] Document target architecture and security principles.
- [ ] Confirm a supported Frappe/ERPNext version combination.
- [ ] Build and install the custom Frappe app in a real Bench environment.

## Stage 1 — Core business platform
- Configure ERPNext company, chart of accounts, taxes, warehouses, items, customers and suppliers.
- Test quotations, sales invoices, purchase invoices, stock and POS.
- Define roles and permissions.

## Stage 2 — School operations
- Evaluate Frappe Education compatibility.
- Configure academic year/term, programmes, students, guardians, attendance and fee structures.
- Test fee collection and reporting with sample data only.

## Stage 3 — SACCO / Chama
- Specify member onboarding, contributions, shares, loan applications, guarantors, approvals, repayments and member statements.
- Decide which standard modules can be reused and which custom DocTypes are required.
- Validate calculations, approvals and audit trail before any live financial use.

## Stage 4 — Retail and business automation
- Configure POS, inventory, purchase workflows, customer records and management reports.
- Add service request and support workflows for TechCARE.

## Stage 5 — Kenyan integrations
- M-Pesa Daraja sandbox integration.
- KRA eTIMS integration assessment and testing.
- Verify tax treatment and reporting with a qualified Kenyan tax professional.

## Stage 6 — Launch
- Security review, backups, restore test, access controls and load testing.
- Deploy to supported, persistent hosting.
- Connect WordPress buttons to the deployed portal.
- Pilot with one consenting client before broader rollout.

## Important
A GitHub repository or Codespace alone does not run a production Frappe server. Do not enter real customer, student, member or financial data until hosting, security, backups and access controls are in place.
