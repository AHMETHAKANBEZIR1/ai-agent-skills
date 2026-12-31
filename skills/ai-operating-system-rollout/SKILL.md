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

Use [the rollout workbook](references/rollout-workbook.md) for a workflow card, data authority matrix, pilot exit checks and a practical example. A first response should state the current bottleneck, one measured or measurable starting workflow, and the next decision its owner needs to make.

Inspired by Luke Pierce's [How to Build an AI Operating System for a 40-Person Firm](https://x.com/lukepierceops/status/2137547429947834793). [Readable article](https://teapawt.net/lukepierceops/article/2137547429947834793). The workflow templates are original adaptations. The author's commercial figures and delivery times are case-specific.
