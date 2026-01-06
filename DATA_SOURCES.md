# Data Sources

This document describes the origin, licensing, and provenance of data in the Enterprise AI Benchmarks repository.

## Data Origin

### Primary Sources

| Source Type | Description | Contribution |
|-------------|-------------|--------------|
| **Good AI Client Engagements** | Direct measurements from consulting projects | ~45% of data |
| **Partner Network** | Vetted partner organizations | ~30% of data |
| **Published Research** | Peer-reviewed and industry publications | ~15% of data |
| **Community Contributions** | Validated external submissions | ~10% of data |

### Source Verification

All data sources undergo verification:

1. **Client Engagements**: Project documentation, system logs, stakeholder sign-off
2. **Partner Network**: Data collection templates, cross-validation, partnership agreements
3. **Published Research**: Methodology review, author verification, citation tracking
4. **Community Contributions**: Documentation requirements, outlier analysis, consistency checks

## Data Licensing

### Benchmark Data License

All benchmark data in this repository is released under:

**[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)**

You are free to:
- **Share** — copy and redistribute the material in any medium or format
- **Adapt** — remix, transform, and build upon the material for any purpose, including commercial

Under the following terms:
- **Attribution** — You must give appropriate credit, provide a link to the license, and indicate if changes were made

### Attribution Format

When using this data, please attribute as:

```
Enterprise AI Implementation Benchmarks by Good AI
https://github.com/GoodAI-Global/industry-benchmarks
Licensed under CC BY 4.0
```

### Third-Party Data

No third-party datasets with restrictive licenses are included. All contributed data has been:
- Cleared for open release by data owners
- Anonymized to remove identifying information
- Aggregated to prevent reverse-identification

## Data Provenance

### Collection Timeline

| Period | Activity | Categories Added |
|--------|----------|------------------|
| 2022-2023 | Initial data collection | Manufacturing, Insurance |
| 2023-2024 | Expansion phase | Healthcare, Aquaculture, General |
| 2024-2025 | Industry expansion | Finance, Retail, Logistics |

### Geographic Distribution

| Region | Approximate % |
|--------|---------------|
| North America | 55% |
| Western Europe | 25% |
| Asia-Pacific | 15% |
| Other | 5% |

*Note: Geographic distribution varies by category. Some industries (aquaculture) have stronger representation from specific regions.*

### Organization Size Distribution

| Size | Approximate % |
|------|---------------|
| Enterprise (>10,000 employees) | 40% |
| Mid-market (1,000-10,000) | 35% |
| SMB (<1,000) | 25% |

## Data Quality Tiers

Each benchmark file includes a `reliability` rating indicating data quality:

| Rating | Sample Size | Confidence | Description |
|--------|-------------|------------|-------------|
| **high** | 50+ | ±12-15% | Mature category with robust data |
| **moderate** | 30-49 | ±15-18% | Established category with good coverage |
| **emerging** | 20-29 | ±18-22% | Newer category, use with appropriate caveats |

## Anonymization Standards

All data is anonymized according to these standards:

### Removed Information
- Organization names and identifiers
- Individual names and roles
- Specific dates (converted to month/year)
- Geographic locations (aggregated to region)
- Technology vendor names
- Contract values and specific financials

### Retained Information (Aggregated)
- Industry category
- Implementation type
- Performance metrics (percentiles only)
- Deployment duration ranges
- Scale indicators (transaction volumes, user counts)

### Re-identification Risk

Measures to prevent re-identification:
- Minimum 20 implementations per benchmark
- No single organization >10% of any category
- Outliers reviewed for uniqueness before inclusion
- Multi-dimensional combinations avoided

## Updates and Corrections

### Data Updates
- Quarterly review cycle (see [METHODOLOGY.md](METHODOLOGY.md))
- New data added; outdated data deprecated
- All changes tracked in [CHANGELOG.md](CHANGELOG.md)

### Corrections
To report data quality issues:
1. Open a GitHub issue with `data-quality` label
2. Email data-quality@goodai.com
3. See [CONTRIBUTING.md](CONTRIBUTING.md) for submission guidelines

### Dispute Process
If you believe benchmark data is inaccurate:
1. Submit evidence with methodology documentation
2. Good AI data quality team reviews within 30 days
3. Resolution: correction, additional context, or rejection with explanation

## Compliance

### Data Protection
- No personal data is collected or stored
- All data is business performance metrics at aggregate level
- GDPR, CCPA compliant by design (no personal data)

### Export Controls
- No export-controlled data or technologies
- Suitable for international distribution

### Industry Regulations
- Healthcare data excludes PHI/PII
- Financial data excludes account-level information
- All data suitable for public release

## Contact

- Data sourcing questions: data@goodai.com
- Licensing questions: legal@goodai.com
- Contribution inquiries: contribute@goodai.com

---

*Last updated: January 2025*
