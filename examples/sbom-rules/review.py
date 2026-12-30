"""Preview one verified creator rule against a fictional team-generated SBOM."""
import argparse
from copy import deepcopy
import json
from pathlib import Path


def load(existing=False):
    path = Path(__file__).with_name("sbom.cdx.json")
    original = json.loads(path.read_text(encoding="utf-8"))
    if existing:
        original["metadata"]["manufacturer"] = {"name": "Northbay Labs"}
    return original


def preview(original, environment):
    proposed = deepcopy(original)
    metadata = proposed["metadata"]
    if environment != "TEST" or metadata["component"]["name"] != "HG-100":
        return proposed, "Skipped. Outside the product or environment."
    if proposed["bomFormat"] != "CycloneDX" or proposed["specVersion"] != "1.6":
        return proposed, "Skipped. This field requires CycloneDX 1.6."
    organization = metadata.setdefault("manufacturer", {})
    if "name" in organization:
        return proposed, "Skipped. Keep the existing creator."
    organization["name"] = "Northbay Wireless"
    proposed["version"] += 1
    return proposed, "Fill the missing creator in a new revision."


def report(original):
    proposed, decision = preview(original, "TEST")
    product = original["metadata"]["component"]
    before = original["metadata"].get("manufacturer", {}).get("name", "(missing)")
    after = proposed["metadata"]["manufacturer"]["name"]
    return "\n".join([
        f"{product['name']} {product['version']} | TEST | CycloneDX 1.6",
        "CycloneDX Creator Organization | Fill if Missing",
        f"Before: {before} | BOM version {original['version']}",
        f"After:  {after} | BOM version {proposed['version']}",
        decision,
        "The preview leaves the original file unchanged.",
    ])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--existing", action="store_true", help="Start with a declared creator")
    print(report(load(parser.parse_args().existing)))
