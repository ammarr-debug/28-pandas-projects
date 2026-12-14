"""Shared data-loading and plotting helpers for the 28 Pandas exercises."""
from __future__ import annotations

import os
import shutil
import urllib.request
from pathlib import Path
from typing import Any

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
SAMPLES_DIR = DATA_DIR / "samples"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def load_csv(
    filename: str,
    *,
    url: str | None = None,
    fallback: str | None = None,
    sep: str = ",",
    encoding: str | None = None,
    **kwargs: Any,
) -> pd.DataFrame:
    """Load a local dataset, optionally download it, or use a labelled sample.

    Local full datasets take priority. Network downloads are skipped when
    PANDAS_PROJECTS_OFFLINE=1. A sample is used only when the full data is
    unavailable, and the fallback is announced in the console.
    """
    local_path = DATA_DIR / filename
    downloaded_path = DATA_DIR / "downloaded" / filename

    for candidate in (local_path, downloaded_path):
        if candidate.exists():
            return pd.read_csv(candidate, sep=sep, encoding=encoding, **kwargs)

    offline = os.getenv("PANDAS_PROJECTS_OFFLINE", "0").strip().lower() in {"1", "true", "yes"}
    if url and not offline:
        try:
            downloaded_path.parent.mkdir(parents=True, exist_ok=True)
            request = urllib.request.Request(url, headers={"User-Agent": "pandas-learning-project/1.0"})
            with urllib.request.urlopen(request, timeout=20) as response, downloaded_path.open("wb") as target:
                shutil.copyfileobj(response, target)
            print(f"Downloaded dataset: {filename}")
            return pd.read_csv(downloaded_path, sep=sep, encoding=encoding, **kwargs)
        except Exception as exc:  # pragma: no cover - depends on external network
            print(f"Could not download {filename}: {exc}")

    if fallback:
        fallback_path = SAMPLES_DIR / fallback
        if fallback_path.exists():
            print(f"Using offline sample data: {fallback_path.name} (not the full source dataset).")
            return pd.read_csv(fallback_path, sep=sep, encoding=encoding, **kwargs)

    extra = f" Download it into {local_path}." if not url else " Check your internet connection or add the source file to data/."
    raise FileNotFoundError(f"Dataset '{filename}' was not found.{extra}")


def load_chipotle() -> pd.DataFrame:
    df = load_csv(
        "chipotle.tsv",
        url="https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv",
        fallback="chipotle_sample.tsv",
        sep="\t",
    )
    if "item_price" in df.columns:
        df["item_price"] = (
            df["item_price"].astype(str).str.replace("$", "", regex=False).str.strip()
        )
        df["item_price"] = pd.to_numeric(df["item_price"], errors="coerce")
    return df


def load_users() -> pd.DataFrame:
    df = load_csv(
        "u.user",
        url="https://raw.githubusercontent.com/justmarkham/DAT8/master/data/u.user",
        fallback="users_sample.txt",
        sep="|",
        header=None,
        names=["user_id", "age", "gender", "occupation", "zip_code"],
    )
    return df


def save_figure(fig, project_number: int, filename: str) -> Path:
    folder = OUTPUT_DIR / f"project_{project_number:02d}"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / filename
    fig.tight_layout()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    print(f"Saved chart: {path.relative_to(ROOT)}")
    return path


def heading(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)
