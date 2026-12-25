# Good.Sort.Content

**Good games. No ads. No strings attached.**

Authoritative puzzle and theme content repository for [Good Sort](https://github.com/phillipfisher/Good.Sort). It contains the complete library across all five modes: Color, Shelf, Shape, Liquid and Mixed. It owns the content formats, schema files, deterministic generator/validation oracle, catalog, original art and reproducible previews. The Good.Sort application repository owns gameplay/runtime design, engine, per-profile save format, Family integration and app releases.

## Current content
- 5 real `.goodsort` puzzle collections, 10 levels each: 50 verified starter puzzles (2 per each of 5 difficulties in each of 5 modes).
- One real `.goodsorttheme` Toy Box theme and authoritative catalog.json with exact length/SHA-256 for each pack.
- Ten original shelf sprites and three avatar frame overlays, PNGs with SHA-256 manifests.
- Eight normative JSON schemas, 25 deterministic generation vectors, negative ZIP fixtures, authoring/validation script, rendered proof previews.

[Content directory](content/) · [File format contract](docs/FORMATS.md) · [Generation](docs/GENERATION.md) · [Content standards & publishing](docs/PUBLISHING.md) · [Artwork](design/README.md) · [Agent instructions](AGENTS.md)

## Validate or author
Python 3.11+, no app/runtime dependency on Python:
```sh
python -m pip install -r tools/requirements.txt
python tools/content.py
python -m unittest discover -s tests -v
```
See [content README](content/README.md) for rebuild instructions. These exact files were migrated byte-for-byte from the app's design commit, 300a744ce247da62cc3ccb746a351ea1464ea4ad. No puzzle ID, generator version, theme revision, published archive or asset has changed.

The app pins a reviewed Content commit at build time and bundles its validated assets, so installation and play remain offline. The catalog may evolve with new packs; the app does not fetch from GitHub at runtime in v1. Never overwrite an existing immutable package or puzzle revision. No ads, purchases, tracking, private player data, store operations or game profile administration here.
