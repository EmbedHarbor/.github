# Does a new W2 release change the light that shipped?

Northbay Wireless shares its W2 module with Demo Devices. When Northbay releases 2.4.0, does the sealed record for Smart Light X1 1.2.1 change?

Run these commands from this directory with Python 3.9 or later. The [script](review.py) reads [fictional records](fixture.json) offline using only the standard library.

```sh
python3 review.py
python3 review.py --revoke
python3 -m unittest -v
```

- **[Active grant](expected.txt)** — Demo Devices can see PROD releases 2.3.0 and 2.4.0. Draft 2.5.0 stays private. The grant in this example excludes original SBOM access.
- **[Revoked grant](alternate.txt)** — Demo Devices loses the live supplier view. Its own sealed record still identifies the W2 2.3.0 reference captured at release.

Try changing the draft to `released` in a copy of the fixture. The active grant now exposes 2.5.0. The OEM must separately choose a new binding for a future product version.

This exercise models one supplier and one partner. It makes no changes to access rights, sends no notifications and retrieves no files.

[Read the release sharing use case](https://embedharbor.com/resources/use-cases/share-future-releases/)
