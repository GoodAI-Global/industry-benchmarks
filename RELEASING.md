# Releasing

This document describes the release process for Enterprise AI Benchmarks.

## Versioning

This project uses [Semantic Versioning](https://semver.org/):

- **MAJOR** (x.0.0): Breaking schema changes or data format changes
- **MINOR** (0.x.0): New benchmarks, new industries, or new metrics
- **PATCH** (0.0.x): Data updates, corrections, or documentation fixes

## Release Schedule

- **Quarterly releases**: Major data updates (new benchmarks, updated sample sizes)
- **Ad-hoc patches**: Critical corrections or documentation fixes

## Release Process

### 1. Prepare the Release

```bash
# Ensure you're on main and up to date
git checkout main
git pull origin main

# Run all tests
make test

# Verify data integrity
make lint
```

### 2. Update Version References

1. Update `CHANGELOG.md`:
   - Move "Unreleased" items to new version section
   - Add release date
   - Summarize key changes

2. Update any version references in documentation

### 3. Create the Release

```bash
# Create annotated tag
git tag -a v0.x.x -m "Release v0.x.x: Brief description"

# Push tag
git push origin v0.x.x
```

### 4. Create GitHub Release

1. Go to [Releases](https://github.com/GoodAI-Global/industry-benchmarks/releases)
2. Click "Draft a new release"
3. Select the tag you just created
4. Title: `v0.x.x`
5. Description: Copy from CHANGELOG.md
6. Publish release

### 5. Post-Release

- Announce on relevant channels
- Update any downstream consumers
- Monitor for issues

## Hotfix Process

For critical fixes that can't wait for the next scheduled release:

```bash
# Create hotfix branch from latest tag
git checkout -b hotfix/description v0.x.x

# Make fix, commit, and push
git push origin hotfix/description

# Create PR to main
# After merge, tag new patch version
```

## Data Update Guidelines

When updating benchmark data:

1. **Document the source** — Update methodology_notes if collection method changed
2. **Recalculate confidence** — Update margin_of_error based on new sample size
3. **Preserve history** — Don't delete old data without archiving
4. **Validate thoroughly** — Run full test suite before release

## Checklist

Before every release:

- [ ] All tests pass (`make test`)
- [ ] JSON lint passes (`make lint`)
- [ ] CHANGELOG.md updated
- [ ] Version tag created
- [ ] GitHub release published
- [ ] CI badge shows passing
