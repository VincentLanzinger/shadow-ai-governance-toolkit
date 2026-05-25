# Shadow AI Risk Taxonomy — Framework Documentation

This document describes the theoretical basis and design decisions behind the six-category risk taxonomy used in the Shadow AI Governance Toolkit.

## Background

Shadow AI refers to AI tools and services adopted by employees or teams without organisational awareness, procurement, or governance oversight. The phenomenon mirrors the earlier concept of *shadow IT* — unsanctioned software and cloud services — but carries distinct risk characteristics driven by the generative and probabilistic nature of modern AI systems:

- **Data reach:** LLMs and generative tools can ingest and re-use large volumes of sensitive input.
- **Output uncertainty:** AI outputs may be plausible but incorrect, biased, or fabricated.
- **Regulatory novelty:** The EU AI Act, sector-specific AI rules, and evolving GDPR guidance create a shifting compliance landscape most organisations are not yet equipped to navigate.

## Category Design Rationale

Categories were designed to be **operationally distinct** (each captures a separate risk axis without redundancy) and **actionable** (each maps to a concrete governance intervention).

### Data Risk (weight: 25 %)
The highest-weight category. Data exposure via AI tools is the most direct and legally consequential risk. GDPR Art. 5 requires purpose limitation and data minimisation; most public AI tools process input data in ways that may not satisfy these requirements without specific contractual controls (e.g., data processing agreements, opt-out of training).

### Compliance & Legal Risk (weight: 20 %)
Regulatory exposure beyond data protection: the EU AI Act imposes requirements on high-risk AI applications; sector-specific rules (financial services, healthcare, critical infrastructure) may require explainability, human oversight, or prohibited specific AI uses. Unreviewed AI adoption can create liability before controls are in place.

### Security & IP Risk (weight: 20 %)
Public AI tools may retain prompts for model improvement; proprietary code, business logic, or strategic content entered as prompts can constitute IP disclosure. Credential hygiene for AI tool accounts is also a distinct attack surface.

### Reliability & Quality Risk (weight: 20 %)
Generative AI systems hallucinate — producing confident, plausible, incorrect outputs. In operational contexts (contract drafting, financial analysis, medical or safety-relevant content) unvalidated AI output can cause material harm. This category specifically targets the absence of human-in-the-loop validation processes.

### Governance & Accountability Risk (weight: 15 %)
A lower weight than the operational categories because governance is an enabler, not a harm vector in itself — but its absence allows all other risks to compound. The EU AI Act and emerging corporate AI governance frameworks (e.g., ISO/IEC 42001) provide reference structures for the controls targeted here.

### Vendor & Dependency Risk (weight: 10 %)
Lowest weight: material but less acute than the direct operational risks. Vendor concentration, data-retention clauses, and the absence of exit strategies become critical only when a vendor incident (outage, policy change, acquisition) triggers operational disruption or retroactive IP disputes.

## Scoring Model

The weighted aggregate score is a deliberate simplification. A more granular model would apply:
- Different weights per question (not just per category)
- Severity modifiers (e.g., regulated-industry context raises compliance weight)
- Interaction terms (e.g., high data risk combined with absent governance amplifies total risk)

These extensions are left for future work and organisational customisation.

## References

- European Commission. (2024). *EU Artificial Intelligence Act* (Regulation (EU) 2024/1689).
- European Parliament. (2016). *General Data Protection Regulation* (Regulation (EU) 2016/679).
- ISO/IEC 42001:2023. *Artificial intelligence — Management system.*
- Gartner. (2023). *Shadow AI: How to govern the use of unsanctioned AI tools.*
