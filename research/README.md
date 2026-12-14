# research/: a citation index

These files only let a reader resolve a citation such as `CAND-076` or a URL named in an `experiments/<id>/spec.md`.
They are not a research record. The sources were read for understanding; no text, image or file of theirs is copied here.

| file | what is in it |
|---|---|
| `candidates.jsonl` | One row per candidate experiment (`CAND-001` to `CAND-501`): `id`, `name` (the title the source gave it), `urls` (public pages), `licence` (as the source page recorded it: "not stated" means the page said nothing). Rows that came from a list of kit titles instead of a web page carry `seed_id` and no URL. |
| `seeds.jsonl` | The seed ids (`SEED-nnn`) that specs cite, each mapped to its candidate row and title. No seed has a public URL of its own. |
| `url_ledger.csv` | Every page the research touched: URL, date fetched (UTC), HTTP status, kind of source, and whether it was read or only skimmed. |

A licence listed here is a fact about a source, not a licence for this repository. Sources under licences that do not
allow adaptation were read for understanding only; each spec declares `licence_provenance: redesign-from-concept`.
