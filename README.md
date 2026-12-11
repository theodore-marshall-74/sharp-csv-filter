# sharp-csv-filter

> Lightweight Python CLI utility (c75e04) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/theodore-marshall-74/sharp-csv-filter.git
cd sharp-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "bravo| delta| cobalt"
csv-filter --verbose
```

## Highlights

- Build `0.1.7` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 theodore-marshall-74.
