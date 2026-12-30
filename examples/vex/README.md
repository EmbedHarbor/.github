# One VEX revision, two OEMs. Which case can close?

Northbay Wireless supplies the same Wi-Fi module to Demo Devices Ltd. and Atlas Controls. Both ask about a vulnerability in HarborLink SDK 4.2. Northbay already published a Vulnerability Exploitability eXchange (VEX) statement for build `W2-230`. Can both customers use it? Can Demo Devices close every alert?

![One supplier and two independent recipients](replies.svg)

## Run the example offline

From this directory, run the following command with Python 3.8 or later. It uses only the standard library.

```sh
python3 review.py
```

Compare your run with [the recorded output](expected.txt). The script replays three events from [the synthetic fixture](evidence.json).

1. **Prepare separate replies.** R1 and R2 each get a reference to `DEMO-W2-07` revision 1. Each simulated reply contains one recipient. R3 concerns a different build, `W2-231`. R4 lacks authorization. The terminal shows the supplier's view of all four requests.
2. **Review the shipped products.** At Demo Devices, the light uses the SDK only through W2-230. Its reviewer confirmed closure against revision 1. The gateway also includes a copy in its own diagnostic tool. That copy still needs investigation. Atlas Controls makes its own decisions outside this example.
3. **Withdraw the evidence.** Northbay discovers the supporting record came from another build. Revision 2 withdraws revision 1. The light loses its sole basis for closure and reopens. Both products need a fresh review of W2-230. Earlier decisions remain visible in the replay.

## Remove the human decision

```sh
python3 review.py --no-confirmation
```

The light now starts at `Awaiting review` and moves to `Investigating`. It never closed, so there is nothing to reopen. The flag ignores the recorded OEM decision without changing any file.

## Check the rules

```sh
python3 -m unittest -v
```

[The tests](test_review.py) change facts in memory. For example, they add an OEM confirmation for the gateway and verify that the uncovered SDK copy still prevents closure. See [review.py](review.py) for the matching and history logic.

## Scope

This standalone teaching model uses fictional companies, one advisory and one supplier build. Build IDs identify SDK sources within this exercise. The JSON is a simplified record of a claim, permissions and decisions. It does not conform to a VEX interchange format.

The script sends no messages, verifies no signatures and applies no patches. It runs independently of the EmbedHarbor service, the ehbom CLI and the GitHub Action. The exercise demonstrates how a team can reuse evidence while retaining responsibility for each product decision.
