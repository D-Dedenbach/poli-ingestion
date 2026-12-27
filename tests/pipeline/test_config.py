import os
from pathlib import Path

import pytest

from document_extraction import config


def test_fails_when_unset_or_parent_missing(monkeypatch, tmp_path):
    monkeypatch.delenv("POLI_DB_PATH", raising=False)
    with pytest.raises(RuntimeError, match="POLI_DB_PATH"):
        config.get_db_path()
    monkeypatch.delenv("POLI_PDF_CACHE_DIR", raising=False)
    with pytest.raises(RuntimeError, match="POLI_PDF_CACHE_DIR"):
        config.get_pdf_cache_dir()
    monkeypatch.setenv("POLI_DB_PATH", str(tmp_path / "missing" / "data.duckdb"))
    with pytest.raises(RuntimeError, match="parent directory missing"):
        config.get_db_path()
    monkeypatch.setenv("POLI_PDF_CACHE_DIR", str(tmp_path / "missing" / "pdf_cache"))
    with pytest.raises(RuntimeError, match="parent directory missing"):
        config.get_pdf_cache_dir()


def test_uses_configured_paths(monkeypatch, tmp_path):
    db = tmp_path / "data.duckdb"
    cache = tmp_path / "pdf_cache"
    cache.mkdir()
    monkeypatch.setenv("POLI_DB_PATH", str(db))
    monkeypatch.setenv("POLI_PDF_CACHE_DIR", str(cache))
    assert config.get_db_path() == db.resolve()
    assert config.get_pdf_cache_dir() == cache.resolve()
