# Verification workbook

## A compact contract

| Field | Record |
| --- | --- |
| Outcome ID and observer | Who can see the result and where it appears |
| Starting condition and action | Representative data, relevant permissions and public entry point |
| Expected effect | Observable success, failure and retry behavior |
| Constraints and priority | Compatibility, budget, operational limits and which requirement wins a conflict |
| Verification | Check, fixture or independent reviewer and what would make it fail |
| Delivery evidence | Revision, environment, check result, approval needed and recovery path |

## Illustrative example

A job can be retried after an interrupted worker run. The outcome is that retrying one job referencing the same export creates exactly one retrievable file. The public success proof is an integration check that interrupts a worker between writing and acknowledging, retries through the usual queue interface, and counts successful exports. A separate assertion checks that the existing export remains readable. Freeze the acceptance condition, use an independent verification run, and report the observed result. A happy-path test alone leaves the interruption behavior open.

## Verification options

- **Existing behavior.** Compare a representative pre-change result when preserving an existing contract matters. Pin the fixture and document its limits.
- **Checks by risk.** Use a regression check for a known failure, a property check for an invariant over many inputs, and a contract check at a service boundary. Try deliberate failures in a test environment when partial writes or retries matter.
- **Independence.** Keep required checks outside the agent's discretion. A maintainer, another approved reviewer, or deterministic CI can assess the change against the frozen criteria. Record unavailable review separately.
- **Drift.** When a requirement changes, link it to the affected check. A useful recurring failure can motivate a narrowly scoped rule or regression check after its owner reviews the decision.

## Release evidence

For an authorized progressive rollout, record the revision and environment, the intended population or traffic stage, the baseline, metric window, action threshold, decision owner, and rollback or recovery procedure. Example signals are error rate, queue lag, or activation completion when they connect to the contract. Start with a small stage and observe the relevant traffic long enough to make the decision meaningful. An inconclusive observation is a reason to hold the stage.

During incidents, a scoped agent can summarize telemetry, identify a candidate regression and prepare a test or patch in isolation. Applying a production change follows the live incident policy and documented permissions.

To evaluate an agent workflow, compare similar tasks on accepted outcomes, escaped defects, lead time, reviewer effort and inference spend. Keep failed attempts and rework in the total cost. Use the result to choose the next bottleneck to address.
