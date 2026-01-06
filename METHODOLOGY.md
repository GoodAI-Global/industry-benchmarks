# Methodology

This document describes how Good AI collects, validates, and maintains the enterprise AI benchmark data in this repository.

## Core Principles

1. **Evidence over opinions** — All data comes from measured outcomes, not projections or vendor claims
2. **Production deployments only** — Pilots and proof-of-concepts are excluded
3. **Anonymized aggregation** — Individual organization data is never disclosed
4. **Transparent limitations** — Every metric includes notes on caveats and context

## Data Collection

### Primary Sources

**Client Implementations**
- Direct measurements from Good AI consulting engagements
- Anonymized and aggregated to protect client confidentiality
- Validated through project documentation and system telemetry

**Partner Network**
- Vetted partner organizations contributing deployment data
- Standardized data collection templates ensure consistency
- Cross-validated against industry benchmarks

**Published Case Studies**
- Peer-reviewed publications with disclosed methodologies
- Industry reports with documented data collection approaches
- Excluded: vendor marketing materials, press releases, unverified claims

### Data Collection Process

1. **Engagement identification**: Identify completed AI implementations meeting inclusion criteria
2. **Metric extraction**: Collect standardized metrics using defined measurement protocols
3. **Context documentation**: Record deployment environment, industry segment, and scale
4. **Anonymization**: Remove all identifying information before aggregation
5. **Validation**: Cross-check against project documentation and stakeholder confirmation

## Inclusion Criteria

For an implementation to be included in the benchmark dataset, it must meet ALL of the following criteria:

### Deployment Duration
- **Minimum 6 months** in production for most categories
- **Minimum 12 months** for categories requiring full business cycles (predictive maintenance, mortality prediction)
- Clock starts from production go-live, not pilot launch

### Production Environment
- Deployed in actual production systems handling real workloads
- Excludes sandbox, staging, or test environments
- Excludes parallel runs without production impact

### Measurement Quality
- Documented baseline metrics from pre-implementation period
- Consistent measurement methodology throughout deployment
- Data collected through automated systems where possible

### Scale Requirements
- Implementation must serve meaningful business function
- Minimum transaction/event volumes vary by category:
  - Claims processing: 10,000+ claims
  - Manufacturing: 90+ days of production data
  - Healthcare: 1,000+ patient interactions or documents
  - LLM implementations: 10,000+ queries

### Independence
- Only one implementation per organization per category
- Prevents over-representation of large enterprises

## Exclusion Criteria

Implementations are excluded if ANY of the following apply:

### Pilot Projects
- Not yet in production deployment
- Running in parallel with manual processes without process ownership
- "Experimental" or "evaluation" status

### Insufficient Data
- Less than minimum deployment duration
- Missing baseline measurements
- Incomplete post-implementation metrics

### Vendor-Sponsored
- Implementations where metrics were collected by the vendor
- Case studies published as vendor marketing
- Benchmarks funded by technology providers

### Anomalous Conditions
- Deployments during major organizational change (merger, acquisition)
- Implementations during crisis periods (pandemic, natural disaster)
- Results influenced by non-AI factors (market changes, regulations)

### Confidentiality Conflicts
- Organization unwilling to contribute anonymized data
- Contractual restrictions on data sharing
- Regulated data that cannot be abstracted

## Metric Standardization

### Percentile Calculation

All metrics are reported as percentiles calculated across the valid sample:

- **p25**: 25th percentile (1st quartile)
- **p50**: 50th percentile (median)
- **p75**: 75th percentile (3rd quartile)
- **p90**: 90th percentile

Percentiles are calculated using linear interpolation when sample size falls between quartile boundaries.

### Unit Standardization

Common units are standardized across all benchmark files:

| Unit | Definition |
|------|------------|
| `percent` | Percentage points or percentage change. For rates (accuracy, detection rate), values are 0-100. For improvements/reductions, values may exceed 100 (e.g., 200% = 3x original). |
| `days` | Calendar days |
| `hours` | Clock hours |
| `minutes` | Clock minutes |
| `dollars` | US dollars (converted at time of measurement) |
| `ratio` | Dimensionless ratio (e.g., 2x, 5x) |
| `milliseconds` | Milliseconds (used for latency metrics) |

### Metric Definitions

Each metric includes:
- **description**: Human-readable explanation of what is measured
- **unit**: Standardized unit of measurement
- **notes**: Context, caveats, measurement considerations

Metric definitions are consistent within categories but may vary across industries to reflect domain-specific measurement standards.

## Validation Process

### Initial Validation
1. **Source verification**: Confirm data origin and collection methodology
2. **Outlier analysis**: Flag values outside 3 standard deviations for review
3. **Consistency check**: Verify metrics align with deployment context
4. **Cross-reference**: Compare against known industry baselines

### Ongoing Validation
1. **Annual review**: Re-validate active implementations annually
2. **Decay analysis**: Monitor for metric degradation over time
3. **Cohort comparison**: Compare new entries against existing dataset

### Dispute Resolution
Contributors may challenge benchmark values through:
1. Submission of alternative data with methodology documentation
2. Review by Good AI data quality team
3. Resolution through additional data collection or metric revision

## Update Frequency

### Quarterly Review Cycle

| Month | Activity |
|-------|----------|
| Q1 (March) | Full dataset review, new implementations added |
| Q2 (June) | Industry-specific updates, methodology refinements |
| Q3 (September) | New category evaluation, schema updates |
| Q4 (December) | Annual validation, deprecation review |

### Version Control

- All changes tracked in git with semantic versioning
- Major version: Schema changes or category restructuring
- Minor version: New metrics or significant data updates
- Patch version: Corrections, note updates, minor refinements

### Deprecation Policy

- Metrics without new data for 18 months are marked for deprecation
- Deprecated metrics remain available for 6 months before removal
- Categories with sample sizes falling below 20 are suspended until data recovers

## Statistical Considerations

### Sample Size Requirements

Minimum sample size of 20 implementations per benchmark file ensures:
- Meaningful percentile calculations
- Reduction of outlier influence
- Statistical stability across updates

Categories with smaller samples are documented as "emerging" with appropriate caveats.

### Confidence Intervals

While percentile values are reported as point estimates, users should consider:
- Smaller samples have wider implicit confidence intervals
- Industry-specific factors may shift distributions for specific organizations
- Temporal factors may affect applicability of historical data

### Bias Considerations

Known sources of potential bias:
- **Selection bias**: Organizations willing to share data may differ systematically from those that don't
- **Survivorship bias**: Failed implementations may be underrepresented
- **Measurement bias**: Self-reported metrics may differ from independently measured
- **Recency bias**: Recent implementations may reflect different technology capabilities

We mitigate these through diverse sourcing, independent validation, and transparent documentation.

## Key Assumptions

This benchmark data is based on the following assumptions:

### Technical Assumptions
- **Comparable technology maturity**: Implementations use production-grade AI/ML systems, not experimental prototypes
- **Standard deployment practices**: Organizations followed reasonable MLOps and deployment practices
- **Representative workloads**: Measured workloads reflect typical production usage, not stress tests or edge cases

### Business Assumptions
- **Organizational readiness**: Implementing organizations had baseline data infrastructure and change management capabilities
- **Resource adequacy**: Projects had sufficient budget, talent, and executive support
- **Process stability**: Business processes were stable during measurement period (no major reorganizations)

### Statistical Assumptions
- **Independence**: Each implementation is independent (no shared models, vendors, or datasets across entries)
- **Stationarity**: Underlying performance distributions are relatively stable over the data collection period
- **Representativeness**: Sample represents the broader population of enterprise AI implementations

### Measurement Assumptions
- **Honest reporting**: Data contributors reported metrics accurately and completely
- **Consistent definitions**: Metric definitions were interpreted consistently across organizations
- **Comparable baselines**: Pre-implementation baselines were measured using similar methodologies

## Limitations

Users should be aware of the following limitations when using this benchmark data:

### Data Limitations
| Limitation | Impact | Mitigation |
|------------|--------|------------|
| **Sample sizes vary by category** | Newer categories (aquaculture, logistics) have wider confidence intervals | Confidence metrics included; reliability ratings provided |
| **Geographic concentration** | Data skews toward North America and Western Europe | Noted in category-specific methodology_notes |
| **Time lag** | Benchmarks reflect implementations completed 6-24 months ago | Quarterly updates; last_updated timestamps |
| **Industry coverage gaps** | Some industries (government, education) underrepresented | New categories added as data becomes available |

### Methodological Limitations
- **No controlled experiments**: All data is observational; causation cannot be definitively established
- **Varying baseline quality**: Pre-implementation baseline measurements vary in rigor
- **Aggregation masks variance**: Percentiles hide within-organization variance and implementation-specific factors
- **Technology evolution**: Rapid AI advancement may make older benchmarks less applicable

### Usage Limitations
- **Not predictive**: Past performance does not guarantee future results for new implementations
- **Context-dependent**: Results depend heavily on organizational factors not captured in metrics
- **Not prescriptive**: Benchmarks show "what" was achieved, not "how" to achieve it
- **Single point in time**: Metrics represent a snapshot; ongoing performance may differ

### What This Data Cannot Tell You
- Whether AI is the right solution for your specific problem
- Which vendor, technology, or architecture to choose
- How long your implementation will take
- What your specific ROI will be
- Whether your organization is ready for AI implementation

## Contact

Questions about methodology should be directed to: methodology@goodai.com

---

*This methodology document is version 1.0, last updated December 2024.*
