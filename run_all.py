"""Run all 28 Pandas project solutions from the repository root."""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT_FILES = sorted((ROOT / "projects").glob("*/solution.py"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Run all 28 Pandas exercises.")
    parser.add_argument("--offline", action="store_true", help="Use bundled sample data instead of attempting downloads.")
    args = parser.parse_args()

    env = os.environ.copy()
    if args.offline:
        env["PANDAS_PROJECTS_OFFLINE"] = "1"

    failures: list[str] = []
    print(f"Running {len(PROJECT_FILES)} projects...", flush=True)
    for index, script in enumerate(PROJECT_FILES, start=1):
        relative = script.relative_to(ROOT)
        print(f"\n[{index:02d}/{len(PROJECT_FILES):02d}] {relative}", flush=True)
        result = subprocess.run([sys.executable, str(script)], cwd=ROOT, env=env)
        if result.returncode != 0:
            failures.append(str(relative))
            print(f"FAILED: {relative}", flush=True)
        else:
            print(f"PASSED: {relative}", flush=True)

    print("\n" + "=" * 70)
    print(f"Completed: {len(PROJECT_FILES) - len(failures)}/{len(PROJECT_FILES)} projects passed.")
    if failures:
        print("Failures:")
        for item in failures:
            print(f" - {item}")
        return 1
    print("All project scripts completed successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
