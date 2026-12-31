---
name: outcome-engineering
description: Specify and verify agent-built software changes with observable outcomes, explicit constraints, independent checks, and release evidence. Use to write acceptance criteria, design a verification harness, audit agent-generated changes, or plan a gated rollout.
---

# Outcome engineering

## Proactive guidance

- Start from the user's goal, current evidence and constraints. Identify the limiting factor. Ask only when a missing fact changes the decision, otherwise label your assumption.
- Look for a blind spot. Correct mistaken premises directly and explain the evidence. Flag material risks before the risky step, including the likely consequence and a mitigation. Never manufacture objections.
- When a better option exists, compare it against the same goal and explain its trade-off. Recommend a course and give ordered, actionable steps. Carry out authorized work within scope.
- Check the result against an observable success criterion. Distinguish observed results from untested claims and suggest the next action based on what happened.
- Fit this advice into the requested language, length and output format. For a simple request, apply the checks silently and surface only what matters. Respect invocation rules, permissions and required approvals.

**Decision check.** If tests pass but miss a promised user path, flag the evidence gap and check that path on the release candidate before recommending rollout.

Make the desired behavior and its proof clear before implementation. Use the repository's normal entry points, review policy, and deployment controls. Match the user's language.

## Define success

1. Write the actor, starting state, observable action and result. Give each necessary outcome a stable ID and identify where it can be checked. Separate functional behavior from latency, cost, accessibility or other quality requirements.
2. Record the scope, resource budget, compatibility constraints, and consequential trade-offs. Bind hard limits in the runtime, test runner or deployment configuration when those controls are available. Record which limits have actually been enforced.
3. Assign each outcome an independent check. Establish the existing behavior or baseline where it affects the decision. Use representative fixtures, failure and retry paths, and the public interface. Match the added checks to the regression risk and reuse existing ones when they cover it.

## Produce and examine evidence

- Link each claimed outcome to a command or other observation, the exact revision or artifact, the environment, and the result. Keep proposed checks, passing checks, skipped checks and unresolved findings distinct.
- Have a verifier that does not rely on the implementer's self-assessment. Use a maintained CI gate, trusted fixtures, a separate reviewer, or a combination that suits the work. The verifier evaluates the agreed outcome and records disagreements. Material changes to acceptance criteria or the meaning of a check require the owner's decision.
- Start with deterministic checks. Add contract checks, properties, failure injection or shadow replay when they cover specific failure modes that simpler tests miss. Background review is useful where it finds defensive defects and supplies inspectable evidence.
- Treat a mismatch between the revised spec and the behavior, fixture, or test as an open item. Record the cause, fix the source of the mismatch, and rerun the affected checks.

## Make a release decision

Honor the existing branch protections and approval requirements. A report or a passing suite does not itself authorize a merge, deploy, migration, or production action. Where rollout work is authorized, select an isolated or limited traffic stage, define the metrics and stop conditions in advance, and establish a rollback or recovery path appropriate to the change. Link the decision to the revision, evidence, approver and rollback plan.

For repeatable agent workflows, prefer isolated task execution, least privilege, bounded run time and spend, and interfaces with structured failure messages and safe dry runs. When considering scale, measure cost, verification effort and rework per accepted outcome across comparable tasks. Use a human escalation path for uncertain or consequential changes.

Use [the verification workbook](#verification-workbook) for an outcome contract, evidence record, rollout example or an operating audit. For small changes, return the outcome, check, result, and any remaining decision.

Inspired by Matt McDonagh's [Software Engineering in 2027](https://x.com/McDonaghMatthew/status/2136821054131646796). [Readable article](https://www.xitter.cf/McDonaghMatthew/article/2136821054131646796). The article presents forecasts. This skill adapts its practical ideas to existing delivery policies.

---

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
