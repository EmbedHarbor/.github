"""Show how one fictional product grant and one sealed OEM reference differ."""

import argparse
import json
from pathlib import Path


def review(data, revoke=False):
    viewer, grant = data["viewer"], data["grant"]
    active = (not revoke and grant.get("active") is True
              and grant["recipient"] == viewer)
    lines = [f"Fictional recipient | {viewer}"]
    if active:
        lines.append(f"Live releases | {grant['supplier']} | {grant['product']}")
        for row in data["versions"]:
            if row["product"] == grant["product"] and row["status"] == "released":
                lines.append(f"  {row['environment']} | {row['version']}")
    else:
        lines.append("Live releases | access unavailable")
    if not active or grant.get("original_sbom") is not True:
        lines.append("Original SBOM | access unavailable")
    snapshot = data["local_snapshot"]
    if snapshot["owner"] == viewer:
        lines.append(f"Local sealed reference | {snapshot['release']} | {snapshot['reference']}")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revoke", action="store_true", help="simulate revoking the grant")
    args = parser.parse_args()
    fixture = Path(__file__).with_name("fixture.json")
    print(review(json.loads(fixture.read_text(encoding="utf-8")), args.revoke))
