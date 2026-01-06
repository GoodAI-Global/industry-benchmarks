"""
Deterministic tests for Enterprise AI Benchmarks.

These tests validate:
1. JSON syntax validity
2. Schema compliance
3. Data consistency
4. Percentile ordering
"""

import json
import pytest
from pathlib import Path

# Constants
REPO_ROOT = Path(__file__).parent.parent
CATEGORIES = [
    'manufacturing', 'insurance', 'aquaculture', 'healthcare',
    'general', 'finance', 'retail', 'logistics'
]
SCHEMA_PATH = REPO_ROOT / 'schema' / 'benchmark-schema.json'
MIN_SAMPLE_SIZE = 20


def get_all_benchmark_files():
    """Collect all benchmark JSON files."""
    files = []
    for category in CATEGORIES:
        cat_path = REPO_ROOT / category
        if cat_path.exists():
            files.extend(cat_path.glob('*.json'))
    return files


def load_schema():
    """Load the benchmark schema."""
    return json.loads(SCHEMA_PATH.read_text())


# Fixtures
@pytest.fixture(scope='module')
def schema():
    """Load schema once per test module."""
    return load_schema()


@pytest.fixture(scope='module')
def benchmark_files():
    """Get all benchmark files."""
    return get_all_benchmark_files()


# Tests
class TestJSONSyntax:
    """Test JSON syntax validity."""

    def test_schema_is_valid_json(self):
        """Schema file must be valid JSON."""
        data = json.loads(SCHEMA_PATH.read_text())
        assert '$schema' in data
        assert data['$schema'] == 'http://json-schema.org/draft-07/schema#'

    def test_all_benchmark_files_are_valid_json(self, benchmark_files):
        """All benchmark files must be valid JSON."""
        for f in benchmark_files:
            try:
                json.loads(f.read_text())
            except json.JSONDecodeError as e:
                pytest.fail(f'{f}: Invalid JSON - {e}')


class TestSchemaCompliance:
    """Test schema compliance."""

    def test_required_fields_present(self, benchmark_files):
        """All benchmark files must have required fields."""
        required = ['_metadata', 'category', 'subcategory', 'last_updated', 'sample_size',
                    'methodology_notes', 'benchmarks']

        for f in benchmark_files:
            data = json.loads(f.read_text())
            for field in required:
                assert field in data, f'{f}: Missing required field "{field}"'

    def test_metadata_fields_present(self, benchmark_files):
        """All benchmark files must have _metadata with required fields."""
        for f in benchmark_files:
            data = json.loads(f.read_text())
            assert '_metadata' in data, f'{f}: Missing _metadata field'
            meta = data['_metadata']
            assert 'type' in meta, f'{f}: Missing _metadata.type'
            assert 'schema_version' in meta, f'{f}: Missing _metadata.schema_version'
            assert meta['type'] in ['observed', 'synthetic', 'illustrative'], \
                f'{f}: Invalid _metadata.type "{meta["type"]}"'

    def test_confidence_fields_present(self, benchmark_files):
        """All benchmark files must have confidence information."""
        for f in benchmark_files:
            data = json.loads(f.read_text())
            assert 'confidence' in data, f'{f}: Missing confidence field'
            conf = data['confidence']
            assert 'level' in conf, f'{f}: Missing confidence.level'
            assert 'margin_of_error_percent' in conf, f'{f}: Missing margin_of_error_percent'
            assert 'reliability' in conf, f'{f}: Missing reliability'

    def test_benchmark_metrics_have_required_fields(self, benchmark_files):
        """Each metric must have description, unit, percentiles, and notes."""
        required = ['description', 'unit', 'p25', 'p50', 'p75', 'p90', 'notes']

        for f in benchmark_files:
            data = json.loads(f.read_text())
            for metric_name, metric in data['benchmarks'].items():
                for field in required:
                    assert field in metric, \
                        f'{f}/{metric_name}: Missing required field "{field}"'


class TestDataConsistency:
    """Test data consistency rules."""

    def test_category_matches_directory(self, benchmark_files):
        """Category field must match directory name."""
        for f in benchmark_files:
            data = json.loads(f.read_text())
            expected = f.parent.name
            assert data['category'] == expected, \
                f'{f}: category "{data["category"]}" != directory "{expected}"'

    def test_subcategory_matches_filename(self, benchmark_files):
        """Subcategory field must match filename (without .json)."""
        for f in benchmark_files:
            data = json.loads(f.read_text())
            expected = f.stem
            assert data['subcategory'] == expected, \
                f'{f}: subcategory "{data["subcategory"]}" != filename "{expected}"'

    def test_sample_size_minimum(self, benchmark_files):
        """Sample size must be at least 20."""
        for f in benchmark_files:
            data = json.loads(f.read_text())
            assert data['sample_size'] >= MIN_SAMPLE_SIZE, \
                f'{f}: sample_size {data["sample_size"]} < {MIN_SAMPLE_SIZE}'

    def test_reliability_valid_values(self, benchmark_files):
        """Reliability must be one of: high, moderate, emerging."""
        valid = {'high', 'moderate', 'emerging'}
        for f in benchmark_files:
            data = json.loads(f.read_text())
            rel = data['confidence']['reliability']
            assert rel in valid, f'{f}: Invalid reliability "{rel}"'


class TestPercentileOrdering:
    """Test percentile ordering logic."""

    def test_higher_is_better_ascending(self, benchmark_files):
        """For higher_is_better metrics: p25 <= p50 <= p75 <= p90."""
        for f in benchmark_files:
            data = json.loads(f.read_text())
            for name, metric in data['benchmarks'].items():
                direction = metric.get('direction', 'higher_is_better')
                if direction == 'higher_is_better':
                    assert metric['p25'] <= metric['p50'] <= metric['p75'] <= metric['p90'], \
                        f'{f}/{name}: Percentiles not ascending for higher_is_better'

    def test_lower_is_better_descending(self, benchmark_files):
        """For lower_is_better metrics: p25 >= p50 >= p75 >= p90."""
        for f in benchmark_files:
            data = json.loads(f.read_text())
            for name, metric in data['benchmarks'].items():
                direction = metric.get('direction', 'higher_is_better')
                if direction == 'lower_is_better':
                    assert metric['p25'] >= metric['p50'] >= metric['p75'] >= metric['p90'], \
                        f'{f}/{name}: Percentiles not descending for lower_is_better'


class TestFileStructure:
    """Test repository file structure."""

    def test_schema_file_exists(self):
        """Schema file must exist."""
        assert SCHEMA_PATH.exists(), 'schema/benchmark-schema.json not found'

    def test_at_least_one_benchmark_per_category(self):
        """Each category should have at least one benchmark."""
        for category in CATEGORIES:
            cat_path = REPO_ROOT / category
            if cat_path.exists():
                files = list(cat_path.glob('*.json'))
                assert len(files) >= 1, f'{category}: No benchmark files found'

    def test_total_benchmark_count(self, benchmark_files):
        """Repository should have expected number of benchmarks."""
        # This is a sanity check - update if benchmarks are added/removed
        assert len(benchmark_files) == 22, \
            f'Expected 22 benchmark files, found {len(benchmark_files)}'


class TestStatisticalValidity:
    """Test statistical validity constraints."""

    def test_confidence_level_is_standard(self, benchmark_files):
        """Confidence level should be 0.95 (95%)."""
        for f in benchmark_files:
            data = json.loads(f.read_text())
            assert data['confidence']['level'] == 0.95, \
                f'{f}: Non-standard confidence level {data["confidence"]["level"]}'

    def test_margin_of_error_reasonable(self, benchmark_files):
        """Margin of error should be between 10% and 25%."""
        for f in benchmark_files:
            data = json.loads(f.read_text())
            moe = data['confidence']['margin_of_error_percent']
            assert 10 <= moe <= 25, \
                f'{f}: Margin of error {moe}% outside expected range'
