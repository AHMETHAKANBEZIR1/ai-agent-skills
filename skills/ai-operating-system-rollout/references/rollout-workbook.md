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
