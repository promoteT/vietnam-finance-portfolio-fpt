"""
Run the FPT valuation project workflow from the repository root.

This orchestrator stops immediately if an upstream step fails, so regenerated
outputs are easier to trust and review.
"""

from pathlib import Path
import subprocess
import sys


PROJECT_ROOT = Path(__file__).resolve().parent
OUTPUT_FOLDER = Path("01_fpt_valuation/output")

STEPS = [
    ("Financial analysis", "01_fpt_valuation/notebooks/financial_analysis.py"),
    ("Price analysis", "01_fpt_valuation/notebooks/price_analysis_template.py"),
    ("DCF model", "01_fpt_valuation/notebooks/dcf_model.py"),
    ("Chart generation", "01_fpt_valuation/notebooks/create_charts.py"),
]


def run_step(step_name: str, script_path: str) -> None:
    """Run one workflow step and stop on failure."""
    print(f"\nRunning: {step_name}")
    print("-" * (len(step_name) + 9))
    result = subprocess.run(
        [sys.executable, script_path],
        cwd=PROJECT_ROOT,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"{step_name} failed. Fix the error above, then rerun.")


def main() -> None:
    """Run every project step in order."""
    print("FPT Valuation Workflow")
    print("======================")
    for step_name, script_path in STEPS:
        run_step(step_name, script_path)

    print("\nWorkflow completed successfully.")
    print(f"Outputs are available in: {OUTPUT_FOLDER}")


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as error:
        print(f"\nError: {error}")
        raise SystemExit(1)
