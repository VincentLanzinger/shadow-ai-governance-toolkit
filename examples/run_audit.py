"""
Minimal example: run a shadow AI audit with sample responses.

Usage
-----
    python examples/run_audit.py

Responses format
----------------
    responses = {
        "<category_id>": [<0_or_1>, ...],   # one int per question
        ...
    }

    0 = risk is controlled or absent
    1 = risk is present

Replace the sample_responses dict with responses collected from your
organisation's survey before running.
"""
import sys
from pathlib import Path

# Allow running from the project root without installing the package.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from shadow_audit import score_responses, to_markdown, CATEGORIES

# ---------------------------------------------------------------------------
# Sample responses — replace with actual survey data.
# ---------------------------------------------------------------------------
sample_responses = {
    "data":        [1, 1, 0, 0],   # 2 of 4 data-risk questions flagged
    "compliance":  [0, 1, 0, 0],
    "security":    [1, 1, 1, 0],
    "reliability": [0, 1, 0, 0],
    "governance":  [1, 1, 0, 0],
    "vendor":      [0, 0, 1, 0],
}

# ---------------------------------------------------------------------------
# Run the audit.
# ---------------------------------------------------------------------------
result = score_responses(sample_responses)

print(f"Overall risk level : {result.overall_risk_level}")
print(f"Overall score      : {result.overall_score:.3f}\n")
print("Per-category breakdown:")
for cs in result.category_scores:
    print(f"  {cs.category_name:<35} raw={cs.raw_score:.2f}  "
          f"weighted={cs.weighted_score:.3f}  [{cs.risk_level}]")

# Generate and save Markdown report.
report = to_markdown(result, org_name="Acme GmbH (Sample)")
out_path = Path("sample_report.md")
out_path.write_text(report, encoding="utf-8")
print(f"\nMarkdown report written to: {out_path.resolve()}")
