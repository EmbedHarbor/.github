# Which shipments need investigation?

A Wi-Fi advisory prompts a review of four batches. The team has already checked the build evidence for each release and recorded its decision in [batches.json](batches.json). The script uses those fictional decisions as inputs.

Run from this directory with Python 3.9 or later. All examples run offline using the standard library.

```sh
python3 review.py
python3 review.py --missing-shipment
python3 -m unittest -v
```

- **[Recorded shipments](expected.txt)**. Of 100,000 units manufactured, 62,000 belong to batches under review. Smart Light X1 accounts for 42,000 known shipments in scope and Gateway G1 for 8,000.
- **[Missing shipment record](alternate.txt)**. The gateway count is unknown. The team can account for 42,000 shipments and must follow up with the factory about batch G-300.

The script reproduces a manual comparison of two product reports. A batch appears once even if multiple findings reference it. The estimates cannot identify individual vulnerable devices or confirm that an upgrade reached them.

[Read the production case](https://embedharbor.com/resources/use-cases/trace-a-vulnerability-to-shipments/)
