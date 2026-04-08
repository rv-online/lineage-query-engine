# Lineage Query Engine

TypeScript lineage exploration project for tracing upstream and downstream dependencies through a graph-style query surface.

## Why This Exists

Intended to resemble data-platform tooling used to answer impact-analysis questions when schemas, jobs, or dashboards change.

## What This Demonstrates

- dependency graph traversal and impact analysis
- query-oriented abstractions instead of hard-coded reports
- platform-focused domain logic with tests

## Architecture

1. assets and dependencies are modeled as graph nodes and edges
1. query functions traverse lineage in both upstream and downstream directions
1. results summarize impact surfaces for engineering review

## Run It

```bash
npm test
npm run build
```

## Verification

Run `npm test` and `npm run build` to validate graph traversal behavior.
