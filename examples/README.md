# Five product security decisions

Pick a case, run it twice and compare the outcome. All files are synthetic. The examples run locally with Python 3.9 or later and need no account, service or Python packages. They illustrate individual decisions and do not connect to EmbedHarbor.

| Case | First run | Change one input |
| --- | --- | --- |
| [Trace a vulnerability to shipments](exposure/) | 50,000 known shipments in batches under review | `--missing-shipment` leaves 42,000 known and one unknown batch |
| [Reuse an SBOM rule](sbom-rules/) | Fill the missing creator in TEST | `--existing` preserves Northbay Labs |
| [Verify a firmware and SBOM pair](firmware-sbom/) | Both files match the manifest | `--swap-sbom` rejects an inventory of the same size from another release |
| [Reconstruct release evidence](evidence-cutoff/) | One assessment meets the cutoff | `--later` includes a second assessment for the same frozen revision |
| [Share future releases](release-sharing/) | Two released versions are visible | `--revoke` ends live access and preserves the OEM’s own sealed reference |

From this directory, try the shipment example.

```sh
cd exposure
python3 review.py
python3 review.py --missing-shipment
python3 -m unittest -v
```

Each folder includes a walkthrough, inputs, tests and two transcripts. Compare the first run with `expected.txt` and the second with `alternate.txt`. The firmware example uses the OpenSSL command for a temporary demo signature when available. Otherwise it reports that verification was skipped. A match alone cannot establish supplier identity.

[Explore all EmbedHarbor use cases](https://embedharbor.com/resources/use-cases/)
