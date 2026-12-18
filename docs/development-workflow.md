# TechCARE Development Workflow

## Goal
Keep development manageable from a phone. Most source changes should be made through GitHub commits and automated checks rather than editing files in the Codespaces terminal.

## Current development setup
- Repository: TechCARE-LTD
- Working branch: feature/techcare-platform-foundation
- Development container: Frappe Bench + MariaDB + Redis
- Target compatibility line: Frappe / ERPNext version 15 for the initial prototype

## One-command Codespaces preparation
After the Codespace has finished building, run this single command in its terminal:

```bash
bash /workspace/scripts/bootstrap_codespace.sh
```

The script checks for an existing Bench before creating one, then downloads ERPNext only if it is not already present. It does not delete existing files, create a site, or install the unfinished TechCARE custom app.

If the script reports that the Bench folder exists but is incomplete, stop and share the exact message. Do not delete folders manually.

## What happens after preparation
The next controlled step is to create a disposable test site, install ERPNext, and verify that the web interface starts. Only after that will the TechCARE app be generated and installed. We will use sample data only.

## Phone-friendly working agreement
- Prefer GitHub file edits and automation over terminal editing.
- Give one terminal command at a time, only when a step cannot be automated remotely.
- Never ask the owner to paste passwords, API secrets, or private keys into chat.
- Do not connect M-Pesa or eTIMS production credentials until sandbox tests and security review are complete.
