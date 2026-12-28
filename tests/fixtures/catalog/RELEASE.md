# Catalog release rehearsal

Training only. Capture actual observations in your own copy. Nothing here authorizes a production action.

## verification
Record the package digest, Python version, environment, test command, time, results and failures. Check the five behaviors in PROJECT.md, inspect the package contents and verify that inputs stay local. A failed, skipped or missing mandatory check blocks acceptance.

## release
- G5 feature acceptance and reviewer links, pending.
- G6 release owner review of the exact package, tests, service owner and recovery plan, pending.
- G7 release owner's explicit authorization for a named operator, package, environment, audience and time window, pending.
- Example rollout after real authorization would start with one workstation, verify a known query, then expand only if expected output and response time hold. Stop on any discrepancy. Record the outcome and decision for each stage.
- For this exercise run the package locally only. No production target exists.

## operations
The support lead checks exit codes, incorrect results and duration without recording query contents. Stop on unexpected output, any crash or a call over five seconds. Withdraw the candidate and revert to the previous approved package or manual lookup. Verify the fallback before closing the incident. No stored state needs migration or restoration.

At G8 the product and service owners compare observed lookup success and time with manual search. Record evidence and decide whether to continue, revise or retire. This exercise has no field results.
