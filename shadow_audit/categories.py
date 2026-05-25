"""
Risk category definitions for the Shadow AI Governance Toolkit.

Each RiskCategory defines one axis of organisational shadow AI exposure:
its relative weight in the overall score and the survey questions
that drive its raw score.
"""
from dataclasses import dataclass, field
from typing import List


@dataclass
class RiskCategory:
    id: str
    name: str
    description: str
    weight: float        # contribution to overall score; all weights sum to 1.0
    questions: List[str] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Taxonomy — edit weights and questions here; scoring logic adapts automatically.
# ---------------------------------------------------------------------------
CATEGORIES: List[RiskCategory] = [
    RiskCategory(
        id="data",
        name="Data Risk",
        description=(
            "Sensitive or regulated data (PII, trade secrets, IP) exposed "
            "to external AI services without appropriate controls."
        ),
        weight=0.25,
        questions=[
            "Do employees upload personal data (names, emails, IDs) to external AI tools?",
            "Is trade-secret or IP-related content used as AI input without DLP controls?",
            "Are AI tools used to process customer data without a consent or legal basis review?",
            "Does the organisation lack a data-classification scheme employees apply when using AI?",
        ],
    ),
    RiskCategory(
        id="compliance",
        name="Compliance & Legal Risk",
        description=(
            "Exposure to regulatory penalties under GDPR, the EU AI Act, "
            "or sector-specific obligations due to unreviewed AI use."
        ),
        weight=0.20,
        questions=[
            "Have AI tools in active use not been reviewed by legal or compliance?",
            "Are AI-generated outputs used in regulated processes without human validation?",
            "Does the organisation lack a register of AI tools and their data flows?",
            "Are employees uninformed of their AI-related compliance obligations?",
        ],
    ),
    RiskCategory(
        id="security",
        name="Security & IP Risk",
        description=(
            "IP leakage, prompt injection vulnerability, and inadequate "
            "credential or access management for AI tools."
        ),
        weight=0.20,
        questions=[
            "Are AI tools accessed on corporate networks without a security review?",
            "Is proprietary source code or business logic entered into AI chat interfaces?",
            "Does the organisation lack a policy on what information may be disclosed to AI tools?",
            "Are AI tool accounts managed outside central SSO or credential policies?",
        ],
    ),
    RiskCategory(
        id="reliability",
        name="Reliability & Quality Risk",
        description=(
            "Unvalidated AI outputs affecting decision quality, product integrity, "
            "or safety in operational processes."
        ),
        weight=0.20,
        questions=[
            "Are AI-generated documents or reports published without human review?",
            "Is AI used in critical decision paths (hiring, pricing, safety) without oversight?",
            "Do employees lack training on AI limitations and failure modes?",
            "Is there no process to detect and correct AI hallucinations in work outputs?",
        ],
    ),
    RiskCategory(
        id="governance",
        name="Governance & Accountability Risk",
        description=(
            "Absence of organisational policy, oversight structures, "
            "or incident tracking for AI use."
        ),
        weight=0.15,
        questions=[
            "Does the organisation have no formal AI usage policy?",
            "Is there no designated role or function responsible for AI governance?",
            "Can the organisation not inventory which AI tools are currently in use?",
            "Are AI-related incidents not reported or tracked?",
        ],
    ),
    RiskCategory(
        id="vendor",
        name="Vendor & Dependency Risk",
        description=(
            "Operational lock-in and unreviewed data-retention or liability terms "
            "from external AI providers."
        ),
        weight=0.10,
        questions=[
            "Have vendor AI data-retention and model-training policies not been assessed?",
            "Are critical workflows dependent on a single external AI provider with no fallback?",
            "Is there no contingency plan if a key AI tool becomes unavailable?",
            "Have AI vendor contracts not been reviewed for IP and liability clauses?",
        ],
    ),
]

# Quick lookup by id
CATEGORY_BY_ID = {c.id: c for c in CATEGORIES}
