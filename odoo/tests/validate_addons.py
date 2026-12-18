"""Static checks for the custom Odoo addons; no database required."""
import ast
import pathlib
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
ADDONS = ROOT / "addons"
errors = []

for manifest in ADDONS.glob("*/__manifest__.py"):
    try:
        data = ast.literal_eval(manifest.read_text(encoding="utf-8"))
        required = {"name", "version", "depends", "data", "installable"}
        missing = required - data.keys()
        if missing:
            errors.append(f"{manifest}: missing manifest keys {sorted(missing)}")
        for relative in data.get("data", []):
            target = manifest.parent / relative
            if not target.is_file():
                errors.append(f"{manifest}: missing data file {relative}")
            elif target.suffix == ".xml":
                try:
                    ET.parse(target)
                except ET.ParseError as exc:
                    errors.append(f"{target}: invalid XML: {exc}")
    except (SyntaxError, ValueError) as exc:
        errors.append(f"{manifest}: invalid manifest: {exc}")

for source in ADDONS.rglob("*.py"):
    try:
        compile(source.read_text(encoding="utf-8"), str(source), "exec")
    except SyntaxError as exc:
        errors.append(f"{source}: Python syntax error: {exc}")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print("TechCARE addon static validation passed.")
