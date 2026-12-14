"""Offline smoke test: every project should execute with bundled sample data."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = sorted((ROOT / "projects").glob("*/solution.py"))


def test_exactly_28_project_solutions_exist():
    assert len(PROJECTS) == 28


def test_all_project_scripts_run_offline():
    env = os.environ.copy()
    env["PANDAS_PROJECTS_OFFLINE"] = "1"

    def run_script(script: Path):
        result = subprocess.run(
            [sys.executable, str(script)],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            timeout=90,
        )
        return script, result

    failures = []
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(run_script, script) for script in PROJECTS]
        for future in as_completed(futures):
            script, result = future.result()
            if result.returncode != 0:
                failures.append((str(script.relative_to(ROOT)), result.stdout, result.stderr))

    assert not failures, "\n\n".join(
        f"{name}\nSTDOUT:\n{stdout}\nSTDERR:\n{stderr}"
        for name, stdout, stderr in failures
    )
