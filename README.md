# Enterprise AI Implementation Benchmarks

**Percentile-based benchmark data from real enterprise AI deployments.**

[![CI](https://github.com/GoodAI-Global/industry-benchmarks/actions/workflows/ci.yml/badge.svg)](https://github.com/GoodAI-Global/industry-benchmarks/actions/workflows/ci.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

---

## What This Is

A curated dataset of AI implementation benchmarks derived from **793 real production deployments** across 8 industries. Each benchmark provides percentile distributions (p25/p50/p75/p90) so you can:

- Set realistic targets based on what organizations actually achieve
- Identify where your implementation falls relative to peers
- Avoid vendor-inflated expectations

**Data sources**: Anonymized metrics from enterprise deployments with minimum 6-12 month production runtime. No pilots, no vendor claims, no theoretical projections.

## What This Is NOT

- **Not a software library** — This is a data repository, not code you install
- **Not real-time data** — Benchmarks are updated quarterly, not continuously
- **Not prescriptive guidance** — We provide the "what", not the "how"
- **Not statistically perfect** — Sample sizes range from 30-62; see confidence intervals in each file
- **Not industry-specific advice** — Context matters; read the notes in each benchmark

---

## Quickstart (< 5 minutes)

### 1. Clone the repository

```bash
git clone https://github.com/GoodAI-Global/industry-benchmarks.git
cd industry-benchmarks
```

### 2. Explore a benchmark

```bash
cat insurance/claims-automation.json | python -m json.tool
```

### 3. Compare your metrics

```python
import json

# Load benchmark
with open('insurance/claims-automation.json') as f:
    benchmark = json.load(f)

# Your metric
your_str = 42  # Your straight-through processing rate

# Compare to percentiles
metric = benchmark['benchmarks']['straight_through_rate']
print(f"p25: {metric['p25']}% | p50: {metric['p50']}% | p75: {metric['p75']}% | p90: {metric['p90']}%")
print(f"Your STR: {your_str}%")

# Output:
# p25: 25% | p50: 42% | p75: 58% | p90: 72%
# Your STR: 42%  (you're at the median)
```

### 4. Validate data integrity

```bash
make test  # Runs schema validation and consistency checks
```

---

## Repository Structure

```
industry-benchmarks/
├── manufacturing/          # 3 benchmarks (OEE, predictive maintenance, quality)
├── insurance/              # 3 benchmarks (claims, fraud, underwriting)
├── aquaculture/            # 3 benchmarks (mortality, feed, water quality)
├── healthcare/             # 2 benchmarks (diagnostic AI, document processing)
├── finance/                # 3 benchmarks (credit scoring, AML, trading)
├── retail/                 # 3 benchmarks (demand, pricing, personalization)
├── logistics/              # 3 benchmarks (routing, warehouse, supply chain)
├── general/                # 2 benchmarks (LLM implementation, computer vision)
├── schema/                 # JSON Schema for validation
├── tools/                  # ROI calculator and utilities
├── tests/                  # Validation test suite
└── docs/                   # GitHub Pages dashboard
```

## Benchmark Format

Each JSON file contains:

```json
{
  "_metadata": {
    "type": "observed",
    "schema_version": "1.0.0",
    "created": "2023-06",
    "source": "client_engagements"
  },
  "category": "insurance",
  "subcategory": "claims-automation",
  "sample_size": 34,
  "confidence": {
    "level": 0.95,
    "margin_of_error_percent": 16.8,
    "reliability": "moderate"
  },
  "benchmarks": {
    "metric_name": {
      "p25": 25,
      "p50": 42,
      "p75": 58,
      "p90": 72,
      "unit": "percent",
      "direction": "higher_is_better",
      "notes": "Context and caveats..."
    }
  }
}
```

| Field | Description |
|-------|-------------|
| `_metadata.type` | `observed` (real data), `synthetic`, or `illustrative` |
| `p25` | Bottom quartile (75% perform better) |
| `p50` | Median performance |
| `p75` | Good performance (top 25%) |
| `p90` | Excellent (top 10%) |
| `direction` | `higher_is_better` or `lower_is_better` |

---

## Documentation

- [METHODOLOGY.md](METHODOLOGY.md) — Data collection, validation, **assumptions, and limitations**
- [DATA_SOURCES.md](DATA_SOURCES.md) — Data origin, licensing, and provenance
- [CONTRIBUTING.md](CONTRIBUTING.md) — How to submit benchmark data
- [SECURITY.md](SECURITY.md) — Vulnerability reporting
- [CHANGELOG.md](CHANGELOG.md) — Release history
- [RELEASING.md](RELEASING.md) — Release process

---

## Development

```bash
# Setup
make setup

# Run tests
make test

# Lint JSON files
make lint

# Clean artifacts
make clean
```

---

## License

[CC-BY-4.0](LICENSE) — Free to use, share, and adapt with attribution.

---

## Disclaimers

> **Important**: Read [METHODOLOGY.md](METHODOLOGY.md) before using this data for decision-making.

- **Past performance ≠ future results**: These benchmarks reflect historical implementations; your results will vary
- **Observational data only**: No controlled experiments; causation cannot be established
- **Context matters**: Industry, organization size, and implementation approach significantly affect outcomes
- **Not prescriptive**: This data shows what others achieved, not how to achieve it
- **Sample limitations**: See `confidence.reliability` in each file for data maturity indicators

For assumptions and detailed limitations, see [METHODOLOGY.md § Key Assumptions](METHODOLOGY.md#key-assumptions) and [§ Limitations](METHODOLOGY.md#limitations).

---

## About

Built by [Good AI](https://goodai.com) — *We Solve What Slows You Down*

Contact: benchmarks@goodai.com
