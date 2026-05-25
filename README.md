# Shadow AI Governance Toolkit

A Python framework for assessing and quantifying organisational risk from unsanctioned AI adoption — structured audit questionnaire, weighted scoring engine, and Markdown report generation.

![Topic](https://img.shields.io/badge/topic-AI_Governance-blueviolet)
![Topic](https://img.shields.io/badge/topic-Risk_Assessment-red)
![Topic](https://img.shields.io/badge/topic-Shadow_AI-darkblue)
![Lang](https://img.shields.io/badge/python-3.10%2B-3776AB)

## Overview

Shadow AI — the adoption of AI tools outside organisational policy, procurement, and oversight — is a growing and systematically underestimated risk in knowledge-work organisations. Employees use public large language models, code assistants, and generative tools to process sensitive data, draft regulated documents, and automate critical workflows, often without legal review, security assessment, or management visibility.

This toolkit operationalises a structured risk assessment methodology: a six-category taxonomy covering data exposure, regulatory compliance, security, reliability, governance, and vendor dependency. A questionnaire-based scoring engine aggregates responses into weighted risk scores per category and produces a structured Markdown report suitable for internal governance reporting or executive briefing.

The framework is designed to be lightweight (minimal dependencies, runs in any Python 3.10+ environment) and extensible — categories, questions, and weights are data-driven and can be adjusted without touching the scoring logic.

> **Research context:** developed alongside a Master's thesis investigation into Shadow AI governance in organisations. See [Disclaimer](#disclaimer).

## Risk Taxonomy

Six risk categories, each weighted by relative governance impact:

| Category | Weight | Scope |
|---|---|---|
| **Data Risk** | 25 % | PII, trade secrets, IP exposed to external AI services |
| **Compliance & Legal Risk** | 20 % | GDPR, EU AI Act, sector-specific regulatory obligations |
| **Security & IP Risk** | 20 % | Intellectual property leakage, credential management, prompt injection |
| **Reliability & Quality Risk** | 20 % | Unvalidated AI outputs in decision-making or production processes |
| **Governance & Accountability Risk** | 15 % | Policy gaps, missing oversight structures, incident tracking |
| **Vendor & Dependency Risk** | 10 % | Operational lock-in, data retention policies, contract review |

Each category contains four binary questions. A response of `1` indicates risk is present; `0` indicates it is controlled or absent.

## How It Works

```
Survey responses (per category)
         │
         ▼
  Per-category raw score = # risk-positive answers / # questions
         │
         ▼
  Weighted score = raw score × category weight
         │
         ▼
  Overall score = Σ weighted scores  [0.0 – 1.0]
         │
         ▼
  Risk level: Low / Medium / High / Critical
         │
         ▼
  Markdown report
```

## Quick Start

```bash
git clone https://github.com/VincentLanzinger/shadow-ai-governance-toolkit.git
cd shadow-ai-governance-toolkit
pip install -r requirements.txt
python examples/run_audit.py
```

Programmatic use:

```python
from shadow_audit import score_responses, to_markdown

responses = {
    "data":        [1, 1, 0, 0],  # 1 = risk present, 0 = controlled
    "compliance":  [0, 1, 0, 0],
    "security":    [1, 1, 1, 0],
    "reliability": [0, 1, 0, 0],
    "governance":  [1, 1, 0, 0],
    "vendor":      [0, 0, 1, 0],
}

result = score_responses(responses)
print(f"Overall risk: {result.overall_risk_level} ({result.overall_score:.2f})")
print(to_markdown(result, org_name="Acme GmbH"))
```

## Risk Scoring Model

| Score range | Risk Level | Interpretation |
|---|---|---|
| 0.00 – 0.24 | Low | Shadow AI exposure is limited and managed. |
| 0.25 – 0.49 | Medium | Some uncontrolled AI adoption; targeted controls recommended. |
| 0.50 – 0.74 | High | Significant shadow AI risk; policy and controls urgently needed. |
| 0.75 – 1.00 | Critical | Pervasive unmanaged AI use; immediate governance action required. |

## Example Report Output

```markdown
# Shadow AI Risk Report — Acme GmbH

**Assessment date:** 2024-08-15
**Overall risk level:** 🟠 **High** (score: 0.53)

_Significant shadow AI risk; policy and controls urgently needed._

---

## Category Breakdown

| Category                    | Raw Score | Weighted | Risk Level  |
|-----------------------------|-----------|----------|-------------|
| Data Risk                   |      0.50 |    0.125 | 🟡 Medium   |
| Compliance & Legal Risk     |      0.25 |    0.050 | 🟢 Low      |
| Security & IP Risk          |      0.75 |    0.150 | 🟠 High     |
| Reliability & Quality Risk  |      0.25 |    0.050 | 🟢 Low      |
| Governance & Accountability |      0.50 |    0.075 | 🟡 Medium   |
| Vendor & Dependency Risk    |      0.25 |    0.025 | 🟢 Low      |
```

## Repository Structure

```
.
├── README.md
├── requirements.txt
├── .gitignore
├── shadow_audit/
│   ├── __init__.py
│   ├── categories.py      # risk taxonomy: categories, weights, questions
│   ├── scorer.py          # scoring engine
│   └── reporter.py        # Markdown report generation
├── examples/
│   └── run_audit.py       # minimal runnable example
└── docs/
    └── risk-taxonomy.md   # extended framework documentation
```

## Installation

```bash
pip install -r requirements.txt
```

Only standard-library and two lightweight dependencies (`PyYAML`, `tabulate`). No ML frameworks required.

## Extending the Toolkit

**Custom categories or weights** — edit `shadow_audit/categories.py`. The scoring engine reads category definitions at runtime; no logic changes needed.

**Additional question levels** — questions are currently binary (0/1). Likert-scale (0–4) scoring can be added by changing the `raw_score` computation in `scorer.py`.

**Integration with survey tools** — parse CSV/Excel survey exports into the `responses` dict format and pass directly to `score_responses()`.

## Academic Details

- **Author:** Vincent Lanzinger
- **Institution:** Hochschule Aalen — Faculty of Management and Business Science
- **Research context:** developed in connection with a Master's thesis on Shadow AI Governance

## Disclaimer

This toolkit is research software developed as a practical artefact alongside academic work on Shadow AI governance. It is intended for internal self-assessment purposes only. The questionnaire, weights, and risk levels reflect a structured literature-informed design and should be adapted to the specific regulatory and operational context of each organisation before use in formal assessments.
