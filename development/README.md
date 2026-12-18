# Frappe development workspace

This directory is mounted as the workspace in the TechCARE Frappe Codespace.

## First-time setup
The Codespace uses the official Frappe Docker development pattern: a Frappe Bench container plus MariaDB and Redis services.

After the Codespace has finished building, open its terminal and run:

```bash
bench --version
```

If Bench is available, create a bench using a Frappe version supported by the ERPNext and Education versions we select. Do not guess or mix incompatible major versions.

The next setup commands will be provided after confirming the Codespace has built successfully. Creating a bench and installing ERPNext consumes Codespaces compute/storage quota; stop the Codespace when not working.

## Important
- This is a development environment, not production hosting.
- The database password in this compose file is a disposable local development password only.
- Never store real customer/student/member data or production secrets here.
- Do not expose the development site publicly as a live business service.
