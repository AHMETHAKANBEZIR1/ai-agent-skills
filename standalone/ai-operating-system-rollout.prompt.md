---
name: ai-operating-system-rollout
description: Audit and phase in an AI-enabled operating system for a small or mid-sized business. Use for mapping workflows, rationalizing business tools, defining systems of record, migrating a department, and introducing governed agents after the core workflow works.
---

# AI operating system rollout

## Proactive guidance

- Start from the user's goal, current evidence and constraints. Identify the limiting factor. Ask only when a missing fact changes the decision, otherwise label your assumption.
- Look for a blind spot. Correct mistaken premises directly and explain the evidence. Flag material risks before the risky step, including the likely consequence and a mitigation. Never manufacture objections.
- When a better option exists, compare it against the same goal and explain its trade-off. Recommend a course and give ordered, actionable steps. Carry out authorized work within scope.
- Check the result against an observable success criterion. Distinguish observed results from untested claims and suggest the next action based on what happened.
- Fit this advice into the requested language, length and output format. For a simple request, apply the checks silently and surface only what matters. Respect invocation rules, permissions and required approvals.

**Decision check.** If two tools disagree on an order status, settle write ownership and reconcile a sample before enabling automated updates.

Build around the way work is actually done. Treat the operating system as the team's processes, data and interfaces together. Match the user's language.

## Discover and simplify

1. Walk through representative cases with frontline operators and owners. Capture triggers, inputs, handoffs, exceptions, duplicated entry, approvals and what done means. Measure volume, handling time, wait time and rework using actual examples when available. Label estimates.
2. Inventory the tools and integrations. Evaluate which functions to consolidate into the core, which specialized or required systems to retain, and which redundant tools can be retired after dependency and retention checks. Confirm owners, export rights, cutover impact and approval before recommending closure.
3. Get the people who own the work to agree on a standard flow and explicitly preserve legitimate exceptions. Eliminate unnecessary steps. Record a metric and an owner for the first workflow.

## Define data and pilot the core

- Identify the entities, stable IDs, relationships, and the authoritative system and write path for each critical field or event. Keep integrations and read models aligned with those authorities. Decide how to handle duplicate data, conflicting updates and audit history before migration.
- Select one department or workflow with material pain, an available owner, and a tractable cutover. Build the minimum daily interface, access controls, and exception flow. Demo it with actual users before moving work. Test role permissions, export or recovery, and reconciliation.
- Choose whether to migrate all cases or start only new cases on a cutover date. Migrate durable master records, identify where in-flight work must finish, and agree how corrections propagate. Require usage, fidelity and support signals before expanding. Keep old access and retention as required until the owner approves retirement.

## Add automation after the workflow holds up

Start with a bounded action and an observable output. Consider document-to-draft intake, drafting from verified records, permission-filtered operational answers, then human-visible assignment and triage. Choose the order according to the workflow's dependencies and risk. Deterministic rules fit stable routing, reminders and status changes. Demonstrate value and correctness before granting additional write permissions.

Define approved data and tools, a human approval point for consequential actions, an exception queue, action logs and a stop procedure. Benchmark model options against the same representative inputs and quality requirements before selecting by cost. Assign a support owner and teach operators both the task flow and how to handle errors or escalations. Avoid assuming a timeline, adoption rate or savings figure without evidence from the business.

Use [the rollout workbook](#rollout-workbook) for a workflow card, data authority matrix, pilot exit checks and a practical example. A first response should state the current bottleneck, one measured or measurable starting workflow, and the next decision its owner needs to make.

Inspired by Luke Pierce's [How to Build an AI Operating System for a 40-Person Firm](https://x.com/lukepierceops/status/2137547429947834793). [Readable article](https://teapawt.net/lukepierceops/article/2137547429947834793). The workflow templates are original adaptations. The author's commercial figures and delivery times are case-specific.

---

# Rollout workbook

## Discover one workflow

| Field | Record |
| --- | --- |
| Case and owner | Representative intake-to-completion case, the operator, and the accountable owner |
| Steps | Trigger, actions, tools, handoffs, approvals, exceptions and completion evidence |
| Baseline | Cases per week, median active minutes, waiting, manual corrections and current quality |
| Redesign | Standard route, legitimate exception routes, removed steps and what still requires judgment |
| Pilot measure | Repeat the baseline measurements, add usage, errors and support demand, and name the decision owner |

Calculate a directional effort baseline from observed case volume and handling time. Separate active work from waiting. Report the sampling window and spread if cases vary significantly. Subtract review, exception handling and operating cost when interpreting savings. Treat capacity reclaimed and cash saved as separate outcomes.

## Decide where data lives

For each critical record, write down the authoritative system, identifier, allowed writers, trigger for changes, downstream readers and who resolves disputes. The authoritative system can differ by field. For example, project status can live in an operations tool while payment status remains authoritative in accounting. Use reconciliation to catch stale copies. Verify migration on a small sample before cutover.

For each tool, record the functions in use, important dependencies, data portability, obligations, and the plan to integrate, replace or retire it. Check that users can still access retained records. Define when it can be removed and how access can be restored if the replacement fails.

## Pass the pilot before expanding

1. Run a representative workflow with the people who will use it. Include at least a standard case, permission boundary, exception, and recovery scenario relevant to the workflow.
2. Agree who owns new cases, in-flight cases and corrections during cutover. Keep a record-count and state reconciliation.
3. Review sustained usage, time, rework and defects against the baseline. Let the workflow owner decide when to expand, hold or roll back.
4. Add one automation or agent with a narrow job. Log record IDs and decisions while keeping sensitive inputs out of unnecessary logs. Measure rejected drafts or escalations alongside successful completions.
5. Train operators on their work, acceptable AI use, who approves a consequential action and how to report a defect. Name the maintainer and review schedule.

## Illustrative pilot

A firm receives work orders as emails with attachments. Choose one group of operators. Map how the order is checked and assigned, identify the operations record that owns order status, and test the new queue before automating. Route new cases into the agreed queue on cutover day, while explicitly deciding where active cases finish. Once operators use the new queue reliably, try a document intake agent that drafts a record with supporting references and leaves ambiguous cases for a human. Compare handling time, missing fields, duplicate records and escalations against the observed baseline. Expand only after the workflow owner reviews the outcome.
