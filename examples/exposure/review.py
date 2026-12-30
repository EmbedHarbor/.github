"""Compare fictional production records already reviewed for one advisory."""
import argparse
import json
from pathlib import Path


def load():
    return json.loads(Path(__file__).with_name("batches.json").read_text(encoding="utf-8"))


def unique_batches(rows):
    batches = {}
    for row in rows:
        made, sent = row["manufactured"], row["shipped"]
        if type(made) is not int or made < 0:
            raise ValueError("Invalid manufactured count")
        if sent is not None and (type(sent) is not int or not 0 <= sent <= made):
            raise ValueError("Invalid shipment count")
        if row["status"] not in ("under investigation", "not affected", "fixed"):
            raise ValueError("Review the batch status before counting")
        if batches.setdefault(row["id"], row) != row:
            raise ValueError("Conflicting records for " + row["id"])
    return list(batches.values())


def counts(rows):
    pending = [r for r in rows if r["status"] == "under investigation"]
    made = sum(r["manufactured"] for r in pending)
    shipments = [r["shipped"] for r in pending if r["shipped"] is not None]
    missing = len(pending) - len(shipments)
    sent = f"{sum(shipments):,}" if shipments or not pending else "unknown"
    summary = f"{made:,} manufactured under review | known shipped: {sent}"
    if missing:
        summary += f" | batches missing shipment data: {missing}"
    return summary


def report(data, missing_shipment=False):
    rows = unique_batches(data["batches"])
    if missing_shipment:
        rows = [dict(r, shipped=None) if r["id"] == "G-300" else r for r in rows]
    lines = [f"Advisory {data['advisory']}"]
    for product in dict.fromkeys(r["product"] for r in rows):
        group = [r for r in rows if r["product"] == product]
        lines.append(f"{product} | {counts(group)}")
        for r in group:
            lines.append(f"  {r['id']} | {r['release']} | {r['status']}")
    lines.extend([
        f"All batches | {sum(r['manufactured'] for r in rows):,} manufactured",
        "Manual comparison across products | " + counts(rows),
        "Batch estimates cannot confirm individual device status.",
    ])
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--missing-shipment", action="store_true", help="Hide the shipment count for G-300")
    print(report(load(), parser.parse_args().missing_shipment))
