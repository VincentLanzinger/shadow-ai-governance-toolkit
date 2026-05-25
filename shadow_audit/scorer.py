"""
Scoring engine for the Shadow AI Governance Toolkit.

Input:  survey responses — dict mapping category_id -> list[int]
        Each int is 0 (risk controlled / absent) or 1 (risk present).

Output: AuditResult with per-category scores and an overall weighted score.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, List, Tuple

from .categories import CATEGORIES, CATEGORY_BY_ID


# ---------------------------------------------------------------------------
# Risk level thresholds — (lower_bound_inclusive, upper_bound_inclusive, label, description)
# ---------------------------------------------------------------------------
_RISK_LEVELS: List[Tuple[float, float, str, str]] = [
    (0.00, 0.2499, "Low",      "Shadow AI exposure is limited and managed."),
    (0.25, 0.4999, "Medium",   "Some uncontrolled AI adoption; targeted controls recommended."),
    (0.50, 0.7499, "High",     "Significant shadow AI risk; policy and controls urgently needed."),
    (0.75, 1.0000, "Critical", "Pervasive unmanaged AI use; immediate governance action required."),
]


def _level_for_score(score: float) -> Tuple[str, str]:
    """Return (risk_label, description) for a normalised score in [0, 1]."""
    for lo, hi, label, desc in _RISK_LEVELS:
        if lo <= score <= hi:
            return label, desc
    return "Critical", _RISK_LEVELS[-1][3]


@dataclass
class CategoryScore:
    category_id: str
    category_name: str
    raw_score: float        # fraction of risk-positive answers in this category [0, 1]
    weighted_score: float   # raw_score × category weight
    risk_level: str         # Low / Medium / High / Critical


@dataclass
class AuditResult:
    category_scores: List[CategoryScore]
    overall_score: float        # Σ weighted_score across categories [0, 1]
    overall_risk_level: str
    overall_description: str

    def as_dict(self) -> dict:
        return {
            "overall_score": round(self.overall_score, 4),
            "overall_risk_level": self.overall_risk_level,
            "categories": [
                {
                    "id": cs.category_id,
                    "name": cs.category_name,
                    "raw_score": round(cs.raw_score, 4),
                    "weighted_score": round(cs.weighted_score, 4),
                    "risk_level": cs.risk_level,
                }
                for cs in self.category_scores
            ],
        }


def score_responses(responses: Dict[str, List[int]]) -> AuditResult:
    """
    Compute a weighted risk score from binary survey responses.

    Parameters
    ----------
    responses : dict
        Mapping of category_id -> list of int (0 = risk absent, 1 = risk present).
        Missing categories default to a raw score of 0.

    Returns
    -------
    AuditResult
    """
    category_scores: List[CategoryScore] = []
    total_weighted = 0.0

    for cat in CATEGORIES:
        answers = responses.get(cat.id, [])
        n = len(cat.questions)

        if not answers:
            raw = 0.0
        else:
            # Clamp answers to {0, 1} for safety, average across provided responses.
            raw = sum(max(0, min(1, a)) for a in answers) / n

        weighted = raw * cat.weight
        total_weighted += weighted

        level, _ = _level_for_score(raw)
        category_scores.append(
            CategoryScore(
                category_id=cat.id,
                category_name=cat.name,
                raw_score=raw,
                weighted_score=weighted,
                risk_level=level,
            )
        )

    overall_level, overall_desc = _level_for_score(total_weighted)

    return AuditResult(
        category_scores=category_scores,
        overall_score=total_weighted,
        overall_risk_level=overall_level,
        overall_description=overall_desc,
    )
