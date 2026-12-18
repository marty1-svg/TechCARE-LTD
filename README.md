# TechCARE Business Systems

A Frappe-based platform foundation for TechCARE Ltd.

## Product direction
- School management: admissions, student records, attendance, fee workflows and reporting.
- SACCO / Chama operations: members, contributions, loans, repayments and statements.
- Retail / POS: items, stock, sales, invoicing and cash-up.
- Business operations: CRM, accounting workflows, service requests and management reports.

## Architecture
- **Frappe Framework** provides the application framework, permissions, DocTypes, workflows and REST API.
- **ERPNext** provides accounting, buying, selling, stock, CRM and point-of-sale foundations.
- **Frappe Education** is evaluated for school-specific workflows.
- **TechCARE Platform** will hold TechCARE-specific configuration and custom workflows.

The WordPress site remains the public marketing site. It will link to the deployed Frappe portal. Server-side API integration may be added later; API secrets must never be placed in public WordPress code.

## Development status
This repository currently contains the project foundation and implementation plan. It is not yet a deployed Frappe site or a production-ready ERP.

## Next steps
1. Create a Frappe Bench in a supported Linux environment.
2. Install compatible Frappe and ERPNext versions.
3. Generate/install the TechCARE custom app from this repository.
4. Configure and test each business module.
5. Deploy to secure hosting before onboarding real clients.
