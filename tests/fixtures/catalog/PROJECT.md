# Catalog search · Training scenario

All decisions below are fictional. They show what to record. No real approval is granted.

## product_brief
A shop assistant wants to find items by part of a name. The current workaround is to scan every row. Test whether a local search command helps before investing in a hosted service. Use three synthetic items and no customer data. Demand and willingness to pay are unknown.

## product_requirements
Given Tea, Coffee and Mint tea, entering “ TEA ” returns Tea and Mint tea in order. Whitespace restores the full list. An unknown term prints “No matches”. Treat punctuation literally. Reject extra arguments with exit code 2. Each demonstration call must finish within five seconds. Exclude accounts, inventory changes, analytics and network access.

## solution_design
A Python command filters three public strings in memory. Trim and case-fold both sides. Avoid regex evaluation, logging and storage. Use an immutable package for distribution. Stop distribution and remove the candidate from use if it fails. Reconsider indexing only after measuring a larger catalog.

## active_task
Implement literal matching in src/catalog.py. Check the packaged command with verify_catalog.py. No new runtime dependencies. Use an isolated training directory and a synthetic query. Link the actual test output and exact artifact digest in the release record before asking for acceptance.

## gate_decisions
Illustrative owner decisions for this exercise only.

| Gate | Example decision and evidence |
|---|---|
| G1 | Product owner limits the experiment to a local prototype. Demand remains unverified. |
| G2 | Product owner accepts the five examples and exclusions above. |
| G3 | Technical lead accepts the local design given the fixed public list and no writes. |
| G4 | Engineering lead confirms the source, packaging command and test plan for the exercise. |
| G5 | Feature owner and engineering reviewer must examine the candidate and actual test output. Pending. |
| G6–G8 | See RELEASE.md. All production decisions are pending. |

A real decision needs the scope, version, human reviewers, date, evidence, residual risk and any remediation deadline.
