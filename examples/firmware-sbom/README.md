# Does this SBOM belong to this firmware?

An OEM ordered the HG-100 gateway release 1.4.2 for PROD. A supplier sent the firmware and a software bill of materials (SBOM). Can the receiving team detect an inventory from the next release even if both inventories have the same size?

[Read the walkthrough](https://embedharbor.com/resources/use-cases/verify-firmware-sbom-pair/) or try the two deliveries offline.

## Run the comparison

Use Python 3.9 or later from this directory. No Python packages or network access are required. If the OpenSSL command is available, the example also signs and verifies the manifest.

```sh
python3 review.py
python3 review.py --swap-sbom
python3 -m unittest -v
```

| Delivery | Firmware | SBOM | Result |
| --- | --- | --- | --- |
| [Original pair](expected.txt) | 1.4.2 | 1.4.2 | Both files match the manifest. |
| [Swapped inventory](alternate.txt) | 1.4.2 | 1.4.3 | Reject the pair. Request the 1.4.2 inventory. |

Both demonstrations exit successfully when they finish. The second reports a rejected pair even though the original manifest still has a valid demo signature. Compare the two 65-byte inventory strings in [evidence.json](evidence.json). Their SHA-256 digests differ.

## What the checks establish

1. The script signs a compact, sorted JSON representation of the fixture manifest with a fresh P-256 demo key and verifies it locally. Temporary files are removed on exit. Without OpenSSL the signature step reports `SKIPPED`, and only the file comparison runs. An OpenSSL error stops the demonstration.
2. The receiving team checks product, version, environment, roles and revisions against a fictional order. Each received byte stream must match the corresponding length and SHA-256 digest.
3. In a real delivery, confirm the expected signer list and trusted keys independently. This exercise creates its own key on each run. It cannot establish supplier identity, approval, or the authenticity of the fixture itself.

These short strings stand in for release files. They cannot establish that an SBOM lists every component in the firmware. This teaching format omits production key management, timestamps and revocation checks. It does not process real delivery packages.
