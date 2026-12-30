"""Compare a fictional OEM delivery with a single release manifest."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


FIXTURE = Path(__file__).with_name("evidence.json")
ORDER = ("HG-100", "1.4.2", "PROD")


def check_signature(source, received):
    """Simulate a supplier signing and a recipient verifying one manifest."""
    openssl = shutil.which("openssl")
    if not openssl:
        return False

    def run(*args, payload=None):
        subprocess.run([openssl, *args], input=payload, check=True,
                       capture_output=True, timeout=10)

    with tempfile.TemporaryDirectory() as folder:
        private = str(Path(folder, "demo.pem"))
        public = str(Path(folder, "public.pem"))
        signature = str(Path(folder, "signature.bin"))
        run("genpkey", "-algorithm", "EC", "-pkeyopt", "ec_paramgen_curve:prime256v1",
            "-out", private)
        run("pkey", "-in", private, "-pubout", "-out", public)
        run("dgst", "-sha256", "-sign", private, "-out", signature, payload=source)
        run("dgst", "-sha256", "-verify", public, "-signature", signature, payload=received)
    return True


def compare(manifest, firmware, sbom):
    scope = (manifest["product"], manifest["release"], manifest["environment"])
    if scope != ORDER:
        raise ValueError("The delivery does not match the requested product, release and environment.")
    files = manifest["files"]
    if set(files) != {"firmware", "sbom"}:
        raise ValueError("The order requires one firmware file and one SBOM.")

    def matches(role, data):
        record = files[role]
        return (record["revision"] == 1 and record["bytes"] == len(data)
                and record["sha256"] == hashlib.sha256(data).hexdigest())

    return matches("firmware", firmware), matches("sbom", sbom)


def review(example, swap=False):
    manifest, samples = example["manifest"], example["samples"]
    # The supplier signs the original manifest before the receiving team picks files.
    original = json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode()
    verified = check_signature(original, original)
    inventory = samples["alternateSbom" if swap else "sbom"]
    firmware_ok, sbom_ok = compare(manifest, samples["firmware"].encode(), inventory.encode())
    pair = "MATCH" if firmware_ok and sbom_ok else "REJECTED"
    return "\n".join([
        "Release " + " ".join(ORDER),
        "Manifest signature " + ("VERIFIED with a temporary demo key" if verified
                                 else "SKIPPED because OpenSSL is unavailable"),
        "Firmware bytes " + ("MATCH" if firmware_ok else "MISMATCH"),
        "SBOM bytes " + ("MATCH" if sbom_ok else "MISMATCH"),
        "File pair " + pair,
        "Supplier identity and SBOM completeness remain unverified.",
    ])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--swap-sbom", action="store_true",
                        help="Supply the inventory for 1.4.3 with firmware 1.4.2.")
    args = parser.parse_args()
    try:
        print(review(json.loads(FIXTURE.read_text(encoding="utf-8")), args.swap_sbom))
    except (subprocess.SubprocessError, OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"Could not verify the demo delivery. {exc}\n")
