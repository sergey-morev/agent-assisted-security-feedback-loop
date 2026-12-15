# A preview fix across three reviews

Fictional illustration only. No application, receipt or execution described here is real. The owner has approved inspection of sanitized preview records in a private chat only. No tools, writes or scheduling. Cost and persistence unknown.

## March 1, 2026 • R1 • baseline

**Owner summary.** The export preview may include private notes. Keep approval pending. Ask the maintainer for the specific preview result.

**Record.** Kite Ledger, kl-81, KL-7, OPEN. Receipt store visible. The suite summary is green but the preview case was skipped. The summary was inspected, the scenario was NOT_RUN. No conclusion on deployed behavior. A previously shared export could still exist elsewhere.

The owner separately commissions a correction and a regression check. A maintainer reports a new build kl-82. That statement alone cannot establish effectiveness.

## March 2 • R2 • [incomplete but consistent](examples/incomplete-report.json)

**Owner summary.** We can no longer see the preview receipt. There are no new alerts. Keep KL-7 open and ask the owner for a sanitized result tied to kl-82.

**Record.** Same scope as R1. Build changed and access was LOST. Receipt collection BLOCKED. No permission to install alternatives. Verification UNKNOWN. The [deliberately invalid record](examples/invalid-report.json) claims success despite this gap.

## March 3 • R3 • [scoped verification](examples/valid-report.json)

**Owner summary.** An independent reviewer checked the receipt against the build register and confirmed that this build omitted private notes in the tested preview. The owner should repeat the check after export changes. Earlier copies and production remain unassessed.

**Record.** Access GAINED since R2. A separate reviewer matched P9 to kl-82 in the authoritative build register on March 3. The assistant inspected the supplied record and relied on that independent confirmation. The intended preview ran with a private note and showed none, as expected. KL-7 RESOLVED as CORRECTED within this scope. No reviewer execution, merge or deployment occurred. Keep the preview case in future release reviews.

## What the note covers

All three reviews use a private excerpt only. The owner confirmed dates and tools off. The reviewer did not independently observe tool settings. The owner keeps the note outside the repository.

| Area | R1 | R2 | R3 | Reason |
|---|---|---|---|---|
| Repository audience | NOT_RUN | NOT_RUN | NOT_RUN | Audience outside scope |
| User access | NOT_RUN | NOT_RUN | NOT_RUN | No access review requested |
| Client data | NOT_RUN | NOT_RUN | NOT_RUN | No client configuration examined |
| App behavior | PARTIAL | BLOCKED | DONE | Preview only. Skipped, then unavailable, then independently confirmed. |
| Agent settings | NOT_RUN | NOT_RUN | NOT_RUN | Configuration outside scope |
| Build process | NOT_RUN | NOT_RUN | NOT_RUN | No build process review |
| Dependencies | NOT_RUN | NOT_RUN | NOT_RUN | No inventory requested |
| Publication history | NOT_RUN | NOT_RUN | NOT_RUN | Earlier copies unexamined |

## What to do next time

Keep the open question and its ID. If a source disappears, ask who can restore the missing evidence. A quieter note may reflect less visibility.

<details>
<summary>Optional developer checks with Python 3.10+</summary>

Run from the guide directory with Python 3.10 or later.

```sh
python3 -I -B tests/test_validate_report.py -v
python3 -I -B tools/validate_report.py examples/valid-report.json
python3 -I -B tools/validate_report.py examples/incomplete-report.json
python3 -I -B tools/validate_report.py examples/invalid-report.json
```

The last command should exit 1. These tests check record consistency. [Behavior exercises](BEHAVIOR_EVALS.md) assess different questions.
</details>
