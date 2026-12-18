# TechCARE Integrated Business Platform

This directory contains the Odoo 20 Community implementation for TechCARE Ltd.

## Development target
- Odoo Community 20.0
- Python 3.12+ (match the selected Odoo 20 deployment image)
- PostgreSQL supported by the selected Odoo 20 release
- Custom addons live in `odoo/addons/`

## Architecture
TechCARE is one Odoo database with shared contacts, accounting, sales, inventory, point of sale and access control. Industry workflows are delivered as separately installable addons:
- `techcare_core`: client organisations and shared platform foundations.
- `techcare_school`: school operations.
- `techcare_sacco`: SACCO and Chama operations.
- `techcare_retail`: retail workflows and POS extensions.
- `techcare_ke_integrations`: Kenyan payment, tax and messaging adapters.

Each customer organisation must be isolated using Odoo company-aware records and record rules. Do not treat a menu or hidden field as a security boundary.

## Current implementation status
The first installable addon scaffold is `techcare_core`. The platform is not yet deployed and no live M-Pesa, KRA eTIMS, SMS or email credentials are configured.

## Development principles
1. Keep the Odoo Community core unmodified; implement customisations as addons.
2. Enforce company-level access on every customer-owned model.
3. Use Kenyan Shillings (KES) and Africa/Nairobi as deployment defaults, while allowing company-specific settings.
4. Never store API secrets in Git. Use deployment environment variables or a secrets manager.
5. Test workflows and accounting effects before enabling live integrations.
