# Choose relevant questions

Use only authorized, sanitized records. No live requests, scans, execution or secret values. Prefer existing platform notifications and owner-provided receipts. Explain exclusions. Missing evidence means unknown.

| Surface | Ask the owner or inspect existing evidence |
|---|---|
| Audience | Does the exact repository or release match the intended visibility and deployment? |
| User boundaries | Do records show how accounts, data rows, files and storage are separated? Are server-side access decisions documented? |
| Client data | Do prior reviews cover browser-visible configuration, personal data, logs and public assets? |
| Application | Are input handling, sign-in, session expiry, recovery and sensitive callbacks covered by actual review evidence? Escalate high-impact functions. |
| Agent | What instructions or settings load automatically? What tools and destinations are actually allowed? If uncontrolled, stop direct access. |
| Dependencies | Compare source and advisory scope with resolved build evidence. A declared range or lock alone cannot prove what was deployed. |
| Build | Are automation permissions, artifact origin, review requirements and treatment of untrusted changes documented? Pinning alone cannot establish trust. |
| History | Consider commit metadata, closed proposals, tags, published sites, release files and past copies. Current removal cannot prove historical absence. |

For repeat reviews prioritize changed surfaces, missing evidence, open signals and expiring decisions. Avoid automatic broad rechecks. Never infer deployment behavior solely from source.

Show every row in the summary, even outside scope. Use NOT_RUN for unexamined areas. N/A needs observed evidence of exclusion. Record a reason for each status.
