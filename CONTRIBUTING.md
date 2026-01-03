# Contributing to Enterprise AI Benchmarks

Thank you for your interest in contributing to the Good AI benchmark repository. Quality benchmark data depends on diverse contributions from organizations implementing AI in production.

## Ways to Contribute

### 1. Submit Implementation Data

Share anonymized metrics from your AI implementations to help build more comprehensive benchmarks.

**Requirements:**
- Production deployment (not pilots or POCs)
- Minimum deployment duration met (see [METHODOLOGY.md](METHODOLOGY.md))
- Documented baseline and post-implementation metrics
- Willingness to provide anonymized data

**Process:**
1. Contact benchmarks@goodai.com with implementation overview
2. Receive data collection template for your category
3. Complete template with anonymized metrics
4. Good AI validates and incorporates into dataset

### 2. Suggest New Categories

Propose new benchmark categories for emerging AI use cases.

**Submit proposals including:**
- Use case description
- Proposed metrics with definitions
- Rationale for standardized measurement
- Estimated available sample size

### 3. Report Issues

Found an error or have concerns about specific benchmarks?

**Open an issue with:**
- Specific benchmark file and metric
- Nature of the concern
- Supporting evidence or rationale
- Suggested correction (if applicable)

### 4. Improve Documentation

Enhance clarity of methodology, usage examples, or metric definitions through pull requests.

## Data Submission Guidelines

### Anonymization Requirements

Before submitting any data, ensure:

- [ ] Organization name removed or anonymized
- [ ] Geographic identifiers generalized (region, not city)
- [ ] Time periods generalized (year, not specific dates)
- [ ] System/vendor names removed unless publicly disclosed
- [ ] Personnel information completely removed
- [ ] Unique identifiers replaced with generic codes

### Data Quality Standards

Submitted data must meet these standards:

**Measurement integrity:**
- Consistent measurement methodology
- Documented baseline period
- Automated collection where possible
- Human review for accuracy

**Contextual documentation:**
- Industry segment
- Organization size category
- Implementation scale
- Deployment environment (cloud/on-premise/hybrid)

**Validation evidence:**
- Source of metrics (system logs, reports, surveys)
- Any known measurement limitations
- Factors that may affect generalizability

### Submission Template

```json
{
  "submission_metadata": {
    "category": "manufacturing",
    "subcategory": "predictive-maintenance",
    "organization_type": "discrete manufacturing",
    "organization_size": "large (5000+ employees)",
    "deployment_region": "North America",
    "deployment_duration_months": 14,
    "submission_date": "2024-12"
  },
  "metrics": {
    "failure_prediction_accuracy": {
      "value": 84,
      "unit": "percent",
      "measurement_method": "Calculated from maintenance logs over 12-month period",
      "baseline_comparison": "N/A - new capability"
    },
    "maintenance_cost_reduction": {
      "value": 23,
      "unit": "percent",
      "measurement_method": "Year-over-year comparison of maintenance spend",
      "baseline_comparison": "Prior year same period"
    }
  },
  "context_notes": "Implementation focused on critical CNC equipment. Sensor coverage at 85% of target assets."
}
```

## Code Contributions

### Schema Updates

When proposing schema changes:

1. Fork the repository
2. Create a feature branch: `feature/schema-update-description`
3. Update `schema/benchmark-schema.json`
4. Validate all existing benchmark files against new schema
5. Update documentation as needed
6. Submit pull request with rationale

### New Benchmark Files

When adding new benchmark files:

1. Ensure file validates against schema
2. Include minimum sample size of 20
3. Complete all required fields
4. Provide comprehensive methodology notes
5. Add entry to README.md category list

### Documentation Updates

For documentation improvements:

1. Maintain consistent tone and formatting
2. Update all affected sections
3. Verify code examples still work
4. Check internal links remain valid

## Review Process

All contributions are reviewed by the Good AI data quality team:

1. **Initial screening**: Verify completeness and format compliance
2. **Validation**: Cross-check data against methodology standards
3. **Integration**: Incorporate into appropriate benchmark files
4. **Publication**: Include in next quarterly update

Typical review timeline: 2-4 weeks

## Recognition

Contributors are acknowledged in:
- Quarterly update release notes
- Annual contributor recognition
- (Optional) Public acknowledgment with permission

## Questions?

- General inquiries: benchmarks@goodai.com
- Technical issues: Open a GitHub issue
- Methodology questions: methodology@goodai.com

---

*Thank you for helping build credible AI benchmarks for the enterprise community.*
