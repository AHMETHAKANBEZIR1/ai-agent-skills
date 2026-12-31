# Practice workbook

## Project and learning card

| Field | Record |
| --- | --- |
| Project | A small problem, intended user, and a result you can show |
| End-to-end operation | The user's action and the path through interface, process, and data |
| Next unknown | The one layer or concept currently blocking progress |
| Learning test | A prediction, experiment, explanation, or modification you can do yourself |
| AI role | Tutor, implementer, or reviewer with a bounded task |
| Evidence | Demo, check, log, and what each demonstrates |
| Review | Wrong assumption, revised plan, and a realistic next session |

## Explore layers when they matter

| When the project hits this question | Learn and demonstrate |
| --- | --- |
| Where does the response come from? | Trace request and response, errors, and interface states using a simple call and the actual logs |
| What survives a restart? | Explain the storage boundary, model a simple relation, and verify behavior after restart |
| Why did this task hang or slow down? | Trace the process, queue, network call, or lock using concrete timing and a minimal reproduction |
| What changes on another machine? | Document runtime config and dependencies, then repeat the build or deployment in an isolated environment |
| Where would it fail at higher load? | Pick a relevant workload, measure one limit, and defend a trade-off before adding infrastructure |
| What does this data mean at a lower level? | Inspect encoding or memory for a small input and check your prediction against an observed result |

## Use AI as a tutor and pair

- **Tutor.** Ask for the smallest truthful mental model, then request a prediction exercise. Explain the answer in your own words and ask the tutor to challenge the explanation.
- **Implementer.** Give one task, the public interface, and a way to check completion. Read the result and make a small manual modification to prove you understand it.
- **Reviewer.** Ask for a missed assumption, an alternate design, and a concrete check that could falsify the implementation. Treat suggestions as leads until verified.

## Illustrative project

Build a tiny reading-list service that saves an item, lists saved items, and still shows them after restart. First, make the basic flow run end to end. Learn request handling by tracing a create call. Learn storage by checking persistence across restarts. Then simulate a duplicate submission, explain why it happens, and test the new behavior. Ask AI to propose alternatives and review the test, while you demonstrate the actual fix and limitations.

For a portfolio artifact, record a one-paragraph problem statement, demo link or reproducible steps, one technical decision with evidence, one issue you resolved, and an honest breakdown of your work and AI assistance. Keep credentials and unapproved private data out of what you share.
