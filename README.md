# Repair Exhibit Reference Receipt

Independent offline portfolio experiment inspired by [Rote's YC profile](https://www.ycombinator.com/companies/rote), which describes using technical repair data with shop estimates. This prototype checks a fictional packet against a supplied active exhibit inventory before internal review; it is not a Rote integration or assertion about its product.

```sh
python main.py demo.json
python -m unittest -v
```

The standard-library CLI accepts a JSON object with nonempty `inventory` and `references` lists. Each entry has an exact case-sensitive exhibit ID and positive integer revision. Inventory contains exactly one assumed current revision per ID. Older references are classified as superseded under that assumption; absent IDs and newer unlisted revisions are missing. Repeated ID/revision pairs are marked duplicate after the first occurrence, independently of other flags.

The synthetic demo has one clean reference, one superseded reference, one duplicate, and one missing reference. It prints HOLD (exit 1); READY is exit 0, and malformed or ambiguous data returns exit 2. It does not open exhibit files, check whether evidence is adequate, advise on repairs or claims, or send anything.
