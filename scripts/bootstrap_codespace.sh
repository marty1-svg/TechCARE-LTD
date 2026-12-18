#!/usr/bin/env bash
set -Eeuo pipefail

# One-command, repeat-safe setup for the TechCARE Codespaces development container.
# This prepares Frappe + ERPNext; it does not create a production site or install
# the unfinished TechCARE custom app.

FRAPPE_BRANCH="${FRAPPE_BRANCH:-version-15}"
WORKSPACE_ROOT="${WORKSPACE_ROOT:-/workspace}"
BENCH_DIR="${BENCH_DIR:-$WORKSPACE_ROOT/development/frappe-bench}"

if ! command -v bench >/dev/null 2>&1; then
  echo "ERROR: 'bench' is not available. Wait for the Codespace container to finish building."
  exit 1
fi

mkdir -p "$(dirname "$BENCH_DIR")"

if [ -d "$BENCH_DIR/apps/frappe" ]; then
  echo "Existing Frappe Bench found at: $BENCH_DIR"
elif [ -d "$HOME/frappe-bench/apps/frappe" ]; then
  BENCH_DIR="$HOME/frappe-bench"
  echo "Existing Frappe Bench found at: $BENCH_DIR"
else
  if [ -e "$BENCH_DIR" ] && [ ! -d "$BENCH_DIR/apps/frappe" ]; then
    echo "ERROR: $BENCH_DIR exists but is not a completed Frappe Bench."
    echo "Please share this message before deleting or replacing anything."
    exit 2
  fi
  echo "Creating Frappe Bench ($FRAPPE_BRANCH)..."
  bench init --frappe-branch "$FRAPPE_BRANCH" "$BENCH_DIR"
fi

cd "$BENCH_DIR"

if [ ! -d apps/erpnext ]; then
  echo "Installing ERPNext source ($FRAPPE_BRANCH)..."
  bench get-app --branch "$FRAPPE_BRANCH" erpnext
else
  echo "ERPNext source is already present; leaving it unchanged."
fi

echo
echo "Preparation complete."
echo "Bench directory: $BENCH_DIR"
echo "Installed app source folders:"
printf ' - %s\n' apps/*
echo
echo "Next: create a test site and install ERPNext. No production site or customer data has been created."
