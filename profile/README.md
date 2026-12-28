# EmbedHarbor

We build open-source tools and a workspace for teams that ship connected products. Start with one software bill of materials (SBOM), then follow it across firmware releases.

| What do you need to do? | Start here |
| --- | --- |
| Inspect a private CycloneDX or SPDX file, preview repairs and undo them offline | [ehbom CLI](https://github.com/EmbedHarbor/ehbom) |
| Check an SBOM on a pull request without uploading it to a service | [ehbom on GitHub Marketplace](https://github.com/marketplace/actions/ehbom-sbom-validator) · [Action source](https://github.com/EmbedHarbor/ehbom-action) |
| See what changed between two firmware releases | [Explore the synthetic HG-100 comparison](https://embedharbor.com/examples/firmware-sbom-diff/?utm_source=github&utm_medium=referral&utm_campaign=ehbom&utm_content=org_firmware) |
| Find the SBOM revision captured for a particular product version | [Explore the EmbedHarbor workspace](https://embedharbor.com/product/sbom-management/?utm_source=github&utm_medium=referral&utm_campaign=ehbom&utm_content=org_product) |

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
