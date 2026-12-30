"""Replay a synthetic supplier and OEM review locally. No messages are sent."""

import argparse
import json
from pathlib import Path


def load():
    return json.loads(Path(__file__).with_name("evidence.json").read_text(encoding="utf-8"))


def prepare_replies(data):
    """Each reply has one recipient and one reference. Skips stay with the supplier."""
    statement = data["statement"]
    reference = f'{data["advisory"]} rev {statement["revision"]}'
    replies, skipped = {}, {}
    for request in data["requests"]:
        key, oem = request["id"], request["oem"]
        if key in replies or key in skipped:
            raise ValueError(f"Duplicate request ID {key}")
        if oem not in data["authorized_oems"]:
            skipped[key] = "no authorization"
        elif request["build"] != statement["build"]:
            skipped[key] = f'{request["build"]} is outside scope'
        elif not statement["published"]:
            skipped[key] = "unpublished statement"
        else:
            replies[key] = {"to": oem, "reference": reference}
    return replies, skipped


def replay(data, replies, use_confirmation=True):
    """Replay one OEM's decisions in order, retaining the reason for each transition."""
    review, statement = data["review"], data["statement"]
    build, rev = statement["build"], statement["revision"]
    received = any(reply["to"] == review["oem"] for reply in replies.values())
    confirmations = review["closure_confirmed_by_oem"] if use_confirmation else {}
    withdrawal = data.get("withdrawal")
    histories = {}
    for product, sources in review["sdk_sources"].items():
        history = histories[product] = []
        uncovered = [source for source in sources if source != build]
        if not received:
            history.append(("Investigating", "no matching reply for this OEM"))
        elif statement["status"] != "not_affected" or not statement["reason"].strip():
            history.append(("Investigating", "no supported not-affected claim"))
        elif not sources or uncovered:
            history.append(("Investigating", "check " + (", ".join(uncovered) or "missing sources")))
        elif confirmations.get(product) != rev:
            history.append(("Awaiting review", "OEM confirmation required"))
        else:
            history.append(("Closed", f"OEM confirmed rev {rev} for the only source"))

        if received and build in sources and withdrawal and withdrawal["withdraws"] == rev:
            state = "Reopened" if history[-1][0] == "Closed" else "Investigating"
            history.append((state, f"rev {rev} withdrawn, reassess {build}"))
    return histories


def report(data, use_confirmation=True):
    statement = data["statement"]
    replies, skipped = prepare_replies(data)
    histories = replay(data, replies, use_confirmation)
    lines = [
        "SIMULATION | No messages sent",
        f'{data["supplier"]} | {statement["module"]} | {statement["build"]}',
        f'{data["sdk"]} | {statement["status"]} | {statement["reason"]}',
        "",
        "Supplier review",
    ]
    for key, reply in replies.items():
        lines.append(f'  {key}  {reply["to"]} -> {reply["reference"]}')
    for key, reason in skipped.items():
        lines.append(f"  {key}  Skipped ({reason})")
    if len(replies) > 1:
        lines.append(f"  {len(replies)} separate replies reuse 1 published revision.")
    lines.extend(["", f'OEM review | {data["review"]["oem"]}'])
    for product, history in histories.items():
        lines.append(f"  {product} | {history[0][0]} ({history[0][1]})")
    event = data.get("withdrawal")
    if event and event["withdraws"] == statement["revision"]:
        lines.extend(["", f'Withdrawal rev {event["revision"]} | {event["reason"]}'])
        for product, history in histories.items():
            if len(history) > 1:
                before, after = history[0][0], history[1][0]
                change = f"{before} -> {after}" if before != after else f"Still {after.lower()}"
                lines.append(f"  {product} | {change} ({history[1][1]})")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-confirmation", action="store_true",
                        help="Ignore the simulated human approval.")
    print(report(load(), use_confirmation=not parser.parse_args().no_confirmation))
