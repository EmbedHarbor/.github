# Reuse a verified SBOM repair

Northbay Wireless generates its own software bill of materials (SBOM) for the HG-100 gateway. Its team has checked the build records and confirmed which organization created the inventory. A **Fill if Missing** rule targets the **CycloneDX Creator Organization** field for this product in TEST.

Run from this directory with Python 3.9 or later. The replay uses the standard library and reads only the [fictional inventory](sbom.cdx.json).

```sh
python3 review.py
python3 review.py --existing
python3 -m unittest -v
```

| Input | Proposed creator | BOM version | Firmware version |
| --- | --- | --- | --- |
| [Missing name](expected.txt) | Northbay Wireless | 1 → 2 | 1.4.3 |
| [Existing name](alternate.txt) | Northbay Labs | 1 → 1 | 1.4.3 |

The second run adds an existing creator to the in-memory input. Both runs leave the original file untouched. The preview changes only `metadata.manufacturer.name` and the BOM document version when the creator is absent. The component list is unchanged.

This exercise models one field in a team-generated CycloneDX 1.6 document. It assumes the source has been checked. Avoid applying the same declaration to supplier uploads. In the workspace, test the rule on a saved revision and inspect the diff before enabling it for future uploads. The script cannot enable a rule or save a revision.

[Read the SBOM rules case](https://embedharbor.com/resources/use-cases/reuse-sbom-repair-rules/)
