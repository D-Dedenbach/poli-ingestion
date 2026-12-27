# poli-ingestion

Independent ingestion component for the Danish politician voting project.

## Purpose

Load OData sources and PDF documents into the shared `raw` and `pdf` DuckDB schemas.

## Prerequisites

- Python 3.12
- `uv`
- `POLI_DB_PATH` pointing to an existing database file whose parent directory exists
- `POLI_PDF_CACHE_DIR` pointing to an existing cache directory parent

## Setup

```bash
uv sync
export POLI_DB_PATH=/absolute/path/to/data/data.duckdb
export POLI_PDF_CACHE_DIR=/absolute/path/to/data/pdf_cache
```

## Verification

```bash
uv run pytest tests/pipeline
```

Expected output: the pipeline test suite passes and no database or cache file is created when configuration is invalid.

## Exclusions

This component does not run dbt transformations or serve HTTP endpoints.
