# EmbedHarbor

We build open-source tools and a workspace for teams that ship connected products. Start with one software bill of materials (SBOM), then follow it across firmware releases.

## Would you approve firmware 1.4.3?

Both SBOMs in our HG-100 example pass format checks. Both list 14 top-level components. Only the older one lists the bootloader. What would you ask the supplier before signing off?

**[Compare the two releases in EmbedHarbor](https://embedharbor.com/examples/firmware-sbom-diff/?utm_source=github&utm_medium=referral&utm_campaign=release_review&utm_content=org)** · No signup or upload needed.

We're inviting five firmware and product security teams to [try the review with synthetic files](https://github.com/EmbedHarbor/ehbom/discussions/17) and share feedback.

## Choose a tool

| What do you need to do? | Start here |
| --- | --- |
| Inspect a private CycloneDX or SPDX file, preview repairs and undo them offline | [ehbom CLI](https://github.com/EmbedHarbor/ehbom) |
| Check an SBOM on a pull request without uploading it to a service | [ehbom on GitHub Marketplace](https://github.com/marketplace/actions/ehbom-sbom-validator) · [Action source](https://github.com/EmbedHarbor/ehbom-action) |
| Compare two of your own SBOMs locally in your browser | [SBOM Diff](https://embedharbor.com/tools/sbom-diff/?utm_source=github&utm_medium=referral&utm_campaign=release_review&utm_content=org_diff) |
| Find the SBOM revision captured for a particular product version | [Explore the EmbedHarbor workspace](https://embedharbor.com/product/sbom-management/?utm_source=github&utm_medium=referral&utm_campaign=ehbom&utm_content=org_product) |

## Beyond SBOM Validation

What would you do after the first check? Follow a fictional release or run the examples locally with Python.

| Decision | Walkthrough | Run it |
| --- | --- | --- |
| Can two OEMs use the same VEX statement? | [Compare private replies](https://embedharbor.com/resources/use-cases/one-vex-two-oems/?utm_source=github&utm_medium=referral&utm_campaign=release_review&utm_content=org_vex) | [Withdraw the evidence](https://github.com/EmbedHarbor/.github/tree/main/examples/vex/) |
| Which shipments need investigation? | [Trace the affected batches](https://embedharbor.com/resources/use-cases/trace-a-vulnerability-to-shipments/?utm_source=github&utm_medium=referral&utm_campaign=release_review&utm_content=org_shipments) | [Remove a shipment count](https://github.com/EmbedHarbor/.github/tree/main/examples/exposure/) |
| Can we reuse a repair on the next build? | [Test a rule](https://embedharbor.com/resources/use-cases/reuse-sbom-repair-rules/?utm_source=github&utm_medium=referral&utm_campaign=release_review&utm_content=org_rules) | [Preserve an existing value](https://github.com/EmbedHarbor/.github/tree/main/examples/sbom-rules/) |
| Does this SBOM belong to this firmware? | [Check the signed pair](https://embedharbor.com/resources/use-cases/verify-firmware-sbom-pair/?utm_source=github&utm_medium=referral&utm_campaign=release_review&utm_content=org_pair) | [Swap the inventory](https://github.com/EmbedHarbor/.github/tree/main/examples/firmware-sbom/) |
| What evidence was available at shipment? | [Review the cutoff](https://embedharbor.com/resources/use-cases/reconstruct-release-evidence/?utm_source=github&utm_medium=referral&utm_campaign=release_review&utm_content=org_evidence) | [Move the date](https://github.com/EmbedHarbor/.github/tree/main/examples/evidence-cutoff/) |

[Explore all use cases](https://embedharbor.com/resources/use-cases/?utm_source=github&utm_medium=referral&utm_campaign=release_review&utm_content=org_all) · [See how one grant covers future releases](https://embedharbor.com/resources/use-cases/share-future-releases/?utm_source=github&utm_medium=referral&utm_campaign=release_review&utm_content=org_share) · [Run the access example](https://github.com/EmbedHarbor/.github/tree/main/examples/release-sharing/)

## Try a reversible repair

On macOS or Linux with Homebrew, install ehbom and run a repair and undo on a bundled synthetic file.

```sh
brew install embedharbor/tap/ehbom
brew test embedharbor/tap/ehbom
```

[Download for Windows, macOS or Linux](https://github.com/EmbedHarbor/ehbom/releases/latest) · [Watch the 45-second demo](https://cdn.jsdelivr.net/gh/EmbedHarbor/ehbom@main/docs/media/ehbom-demo-45s.mp4) · [Try a sample online](https://embedharbor.com/tools/sbom-validator-and-repair/?utm_source=github&utm_medium=referral&utm_campaign=ehbom&utm_content=org_sample)

The CLI runs offline. A validation result covers the checks you selected. The hosted validator sends uploaded files to EmbedHarbor for assessment. Use the bundled examples for public discussions and keep private inventories local.

## Join the project

[Share a use case](https://github.com/EmbedHarbor/ehbom/discussions) or [pick a starter issue](https://github.com/EmbedHarbor/ehbom/labels/good%20first%20issue). We especially welcome small examples of confusing diagnostics and reproducible tests.

Report suspected vulnerabilities privately using our [security policy](https://github.com/EmbedHarbor/.github/blob/main/SECURITY.md). Please keep customer data and credentials out of public issues.

[Website](https://embedharbor.com/) · [Contact](mailto:danny.wu@embedharbor.com)
