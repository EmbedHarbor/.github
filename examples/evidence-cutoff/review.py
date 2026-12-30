"""Compare assessment availability for one fictional sealed release."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def instant(value):
    stamp = datetime.fromisoformat(value)
    if stamp.tzinfo is None:
        raise ValueError("Use an explicit UTC offset for each timestamp")
    return stamp.astimezone(timezone.utc)


def review(data, later=False):
    release = data["release"]
    sealed = instant(release["sealed_at"])
    cutoff = instant(data["cutoffs"]["later" if later else "shipment"])
    if cutoff < sealed:
        raise ValueError("The selected release was not sealed by this cutoff")
    lines = [
        f"Fictional release | {release['id']} | sealed {sealed:%Y-%m-%d} UTC",
        f"Frozen SBOM revision {release['sbom_revision']}",
        f"Evidence cutoff | {cutoff:%Y-%m-%d %H:%M} UTC",
    ]
    selected = 0
    for item in data["assessments"]:
        if (item["release"] != release["id"]
                or item["sbom_revision"] != release["sbom_revision"]
                or item.get("readable") is not True):
            continue
        available = instant(item["available_at"])
        if available <= cutoff:
            lines.append(f"  {available:%Y-%m-%d} | {item['name']}")
            selected += 1
    lines.append(f"Assessments available by cutoff | {selected}")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--later", action="store_true", help="use the June 20 cutoff")
    args = parser.parse_args()
    fixture = Path(__file__).with_name("fixture.json")
    print(review(json.loads(fixture.read_text(encoding="utf-8")), args.later))
