# Enterprise AI Implementation Benchmarks

**Based on real-world deployments, not vendor marketing.**

This repository contains benchmark data from enterprise AI implementations across multiple industries. Every metric is derived from actual production deployments—no pilot projects, no vendor claims, no theoretical projections.

*Built by [Good AI](https://goodai.com) — We Solve What Slows You Down*

---

## Why This Data Exists

CTOs and technical leaders need credible data to set realistic expectations for AI initiatives. Vendor benchmarks are optimistic. Analyst reports are vague. Internal pilots don't reflect production reality.

This repository provides percentile-based benchmarks from validated enterprise deployments, giving you:

- **Realistic targets** — What typical organizations actually achieve
- **Stretch goals** — What top performers accomplish
- **Warning signs** — When your implementation is underperforming

## Benchmark Structure

Each benchmark file follows a consistent schema with percentile-based metrics:

| Percentile | Meaning | Use Case |
|------------|---------|----------|
| **p25** | Bottom quartile | Red flag if you're here |
| **p50** | Median | Typical outcome |
| **p75** | Good | Reasonable target |
| **p90** | Excellent | Top performers |

## Quick Start

### Browse the Data

```
industry-benchmarks/
├── manufacturing/
│   ├── oee-improvement.json
│   ├── predictive-maintenance.json
│   └── quality-inspection.json
├── insurance/
│   ├── claims-automation.json
│   ├── fraud-detection.json
│   └── underwriting-automation.json
├── aquaculture/
│   ├── mortality-prediction.json
│   ├── feed-optimization.json
│   └── water-quality-monitoring.json
├── healthcare/
│   ├── diagnostic-ai.json
│   └── document-processing.json
├── finance/
│   ├── credit-scoring.json
│   ├── aml-detection.json
│   └── trading-analytics.json
├── retail/
│   ├── demand-forecasting.json
│   ├── pricing-optimization.json
│   └── personalization.json
├── logistics/
│   ├── route-optimization.json
│   ├── warehouse-automation.json
│   └── supply-chain-visibility.json
├── general/
│   ├── llm-implementation.json
│   └── computer-vision.json
└── tools/
    └── roi-calculator.json
```

### Python Example

```python
import json
from pathlib import Path

def load_benchmark(category: str, subcategory: str) -> dict:
    """Load a benchmark file by category and subcategory."""
    path = Path(f"{category}/{subcategory}.json")
    with open(path) as f:
        return json.load(f)

def get_metric(benchmark: dict, metric_name: str) -> dict:
    """Extract a specific metric from a benchmark."""
    return benchmark["benchmarks"].get(metric_name)

def evaluate_performance(metric: dict, value: float) -> str:
    """Evaluate where a value falls in the percentile distribution."""
    if value <= metric["p25"]:
        return "below_p25"
    elif value <= metric["p50"]:
        return "p25_to_p50"
    elif value <= metric["p75"]:
        return "p50_to_p75"
    elif value <= metric["p90"]:
        return "p75_to_p90"
    else:
        return "above_p90"

# Example: Evaluate your claims processing performance
claims = load_benchmark("insurance", "claims-automation")
str_metric = get_metric(claims, "straight_through_rate")

your_str = 42  # Your straight-through rate
result = evaluate_performance(str_metric, your_str)
print(f"Your STR of {your_str}% is in the {result} range")
# Output: Your STR of 42% is in the p50_to_p75 range
```

### JavaScript/Node.js Example

```javascript
const fs = require('fs');
const path = require('path');

function loadBenchmark(category, subcategory) {
  const filePath = path.join(__dirname, category, `${subcategory}.json`);
  return JSON.parse(fs.readFileSync(filePath, 'utf8'));
}

function evaluatePerformance(metric, value) {
  if (value <= metric.p25) return 'below_p25';
  if (value <= metric.p50) return 'p25_to_p50';
  if (value <= metric.p75) return 'p50_to_p75';
  if (value <= metric.p90) return 'p75_to_p90';
  return 'above_p90';
}

function getPercentileTarget(metric, targetPercentile) {
  return metric[`p${targetPercentile}`];
}

// Example: Set targets for manufacturing OEE improvement
const oee = loadBenchmark('manufacturing', 'oee-improvement');
const oeeMetric = oee.benchmarks.oee_improvement_percent;

console.log(`Target OEE improvement (p75): ${getPercentileTarget(oeeMetric, 75)}%`);
console.log(`Stretch goal (p90): ${getPercentileTarget(oeeMetric, 90)}%`);
// Output: Target OEE improvement (p75): 15%
// Output: Stretch goal (p90): 25%
```

### JSON Schema Validation

All benchmark files conform to the schema at `schema/benchmark-schema.json`. Validate your contributions:

```bash
# Using ajv-cli
npm install -g ajv-cli
ajv validate -s schema/benchmark-schema.json -d "manufacturing/*.json"

# Using Python jsonschema
pip install jsonschema
python -c "
import json
from jsonschema import validate
from pathlib import Path

schema = json.loads(Path('schema/benchmark-schema.json').read_text())
for f in Path('manufacturing').glob('*.json'):
    validate(json.loads(f.read_text()), schema)
    print(f'{f}: valid')
"
```

## Understanding the Data

### Sample Size Requirements

All benchmarks require a minimum sample size of 20 implementations to ensure statistical validity. Smaller samples are excluded until sufficient data is collected.

### Percentile Interpretation

- **p25 (25th percentile)**: 75% of implementations perform better than this
- **p50 (50th percentile)**: The median—half perform better, half perform worse
- **p75 (75th percentile)**: Only 25% of implementations perform better
- **p90 (90th percentile)**: Top 10% of implementations

### Confidence Intervals

Each benchmark file includes statistical confidence information:

```json
"confidence": {
  "level": 0.95,
  "margin_of_error_percent": 14.3,
  "reliability": "moderate"
}
```

| Reliability | Sample Size | Margin of Error | Interpretation |
|-------------|-------------|-----------------|----------------|
| **high** | 50+ | <15% | Production-ready benchmarks |
| **moderate** | 30-49 | 15-18% | Reliable with caveats |
| **emerging** | 20-29 | 18-22% | Directionally useful, expect variance |

### Metric Notes

Each metric includes contextual notes explaining:
- Measurement methodology
- Common factors affecting results
- Industry-specific considerations
- Caveats and limitations

Read these notes before using the benchmarks for planning.

## Data Quality Standards

See [METHODOLOGY.md](METHODOLOGY.md) for complete details on:
- Data collection approach
- Validation criteria
- Update frequency
- Exclusion criteria

## Contributing

We welcome contributions from organizations willing to share anonymized implementation data. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

This data is released under [CC-BY-4.0](LICENSE). You are free to use, share, and adapt the data with attribution.

## About Good AI

Good AI is a premium enterprise AI consultancy. We believe in evidence over opinions and leverage over lore.

**We Solve What Slows You Down.**

- Website: [goodai.com](https://goodai.com)
- Contact: benchmarks@goodai.com

---

*Last updated: December 2024*
