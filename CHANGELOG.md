# Changelog

All notable changes to the Enterprise AI Benchmarks repository will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2025-01

### Added
- Initial release of enterprise AI implementation benchmarks
- **8 Industry Categories**:
  - Manufacturing (3 benchmarks): OEE improvement, predictive maintenance, quality inspection
  - Insurance (3 benchmarks): Claims automation, fraud detection, underwriting automation
  - Aquaculture (3 benchmarks): Mortality prediction, feed optimization, water quality monitoring
  - Healthcare (2 benchmarks): Diagnostic AI, document processing
  - Finance (3 benchmarks): Credit scoring, AML detection, trading analytics
  - Retail (3 benchmarks): Demand forecasting, pricing optimization, personalization
  - Logistics (3 benchmarks): Route optimization, warehouse automation, supply chain visibility
  - General (2 benchmarks): LLM implementation, computer vision
- **22 benchmark files** with 793 total implementations analyzed
- JSON Schema for benchmark validation (`schema/benchmark-schema.json`)
- `direction` field for metrics (`higher_is_better` / `lower_is_better`)
- Statistical confidence intervals with margin of error
- GitHub Pages dashboard (`docs/index.html`)
- ROI calculator (`tools/roi-calculator.json`)

### Infrastructure
- CI/CD pipeline with lint, test, and validation jobs
- Deterministic test suite with pytest
- Makefile for common operations
- Dependabot configuration for dependency updates
- CODEOWNERS for review automation

### Documentation
- README with "What it is / What it isn't" clarity
- METHODOLOGY.md - Data collection approach
- CONTRIBUTING.md - Contribution guidelines
- SECURITY.md - Vulnerability reporting
- CODE_OF_CONDUCT.md - Community standards
- RELEASING.md - Release process
- CC-BY-4.0 license

### Data Quality
- All benchmarks meet 30+ sample size threshold
- All files have "moderate" or "high" reliability rating
- Margin of error calculated at 95% confidence level
