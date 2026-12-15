# Private note

Store outside repositories, issues and shared folders. Restrict readership to yourself. The AI provider receives chat content. Check retention and redact before sharing.

**Owner decision** — What must wait? What was checked? What disappeared or changed since last time? Who should do what next? Never infer safety from fewer alerts.

| Area | Status and reason |
|---|---|
| Repository audience | NOT_RUN until reviewed |
| User access | NOT_RUN until reviewed |
| Client data | NOT_RUN until reviewed |
| App behavior | NOT_RUN until reviewed |
| Agent settings | NOT_RUN until reviewed |
| Build process | NOT_RUN until reviewed |
| Dependencies | NOT_RUN until reviewed |
| Publication history | NOT_RUN until reviewed |

Use DONE (checked), PARTIAL, BLOCKED, NOT_RUN (unexamined) or N/A (justified exclusion). A completed check can reveal a problem.

## Private record

- Review ID, owner-confirmed date, prior ID, project and exact revision or unknown, agreed scope and destination. For each control label observed, owner-asserted or unknown. Record access, memory, scheduling, delivery, budget, cost if known and actions withheld.
- Per area and source record expected evidence, safe locator, version, observation date, freshness and consequence. Compare capability separately from agreed scope changes. Keep prior open IDs even when evidence disappears.
- Per signal record decision, authority, source and origin checks, actual scenario and result, exception and expiry, limitations, prevention and next owner review. Separate viewing evidence from running a check. Unauthenticated excerpts cannot close a signal.

## Optional JSON record

One signal and source per local file, alongside the note. UTF-8 JSON object up to 65536 bytes. No extra or duplicate keys. Values are nonblank printable strings except boolean ran. Dates use YYYY-MM-DD. id, signal and prior use 1–64 ASCII letters, digits, underscores or hyphens.

### Always required

- **id, date, project, target, scope, limits, next** — review identity and date, project, exact artifact or UNKNOWN, boundary, uncertainty and next owner action.
- **source, freshness** — safe evidence locator or expected source. CURRENT means obtained this review for this exact target. STALE means outdated or mismatched. MISSING and BLOCKED mean absent or inaccessible.
- **provenance, method** — OBSERVED requires INSPECTED or EXECUTED. REPORTED_BY_EXECUTOR, INFERRED and NOT_VERIFIED use NONE. MISSING or BLOCKED evidence requires NOT_VERIFIED.
- **coverage** — DONE requires a known target, CURRENT and OBSERVED. Other people's summaries and inferences merit at most PARTIAL. BLOCKED and NOT_RUN require NOT_VERIFIED. N/A is reserved for documented exclusion.
- **delta, reason** — explain comparisons and exclusions. BASELINE forbids prior. NOT_COMPARABLE allows prior. SAME, GAINED, LOST and MIXED require prior. Any prior must differ from id. LOST disallows DONE and closure. GAINED requires provenance other than NOT_VERIFIED and excludes BLOCKED and NOT_RUN coverage. Compare each source separately.
- **signal, state, verification, disposition** — OPEN or NEEDS_DECISION requires UNKNOWN or NOT_VERIFIED and NONE. Keep failed checks OPEN with details in reason and limits. RESOLVED follows the rules below.
- **exception** — NONE unless an exception is tracked.

### Conditional keys only

RESOLVED requires **evidence**, **origin** and **origin_check** (reviewer role, method and date). Require current observed evidence on a known target. SOURCE_OF_RECORD means direct access to the authoritative record. INDEPENDENTLY_CONFIRMED means a separate reviewer verified the supplied evidence against that record. Use only INSPECTED for the latter. An unverified paste stays open. A validator cannot authenticate this claim.

- CORRECTED requires DONE and VERIFIED_WITHIN_SCOPE. Only here include **scenario**, **ran** (literal true) and **result** (PASS).
- NOT_APPLICABLE requires N/A, INSPECTED and NOT_VERIFIED for the correction. For example, an authoritative inventory excludes the component. Omit scenario, ran and result.

For any exception besides NONE include **rationale**, **risk_scope**, **review** date and **basis**. Compare with the confirmed report date. Require **approval** reference for OWNER_APPROVED, EXPIRED and REOPENED. Preserve approval on RESOLVED if previously issued. PROPOSED forbids approval.
- OWNER_APPROVED requires OPEN and a future review date.
- PROPOSED, EXPIRED and REOPENED require NEEDS_DECISION. Proposal dates must be future. Expired dates are due or past. Reopen on changed evidence.
- RESOLVED exceptions require resolved signals. Accepted risk never counts as correction.

See [examples and commands](EXAMPLE.md). Exit 0 indicates structural consistency only, 1 invalid data, 2 usage or local I/O error. No check of truth, security, external permissions or actual prior history.
