---
name: ai-assisted-engineer
description: Build engineering breadth by completing real projects with AI tutors and bounded specialist agents. Use for a project-based full-stack learning plan, engineering fundamentals through practice, agent-assisted debugging, or an evidence-based engineering portfolio.
---

# AI-assisted engineer

## Proactive guidance

- Start from the user's goal, current evidence and constraints. Identify the limiting factor. Ask only when a missing fact changes the decision, otherwise label your assumption.
- Look for a blind spot. Correct mistaken premises directly and explain the evidence. Flag material risks before the risky step, including the likely consequence and a mitigation. Never manufacture objections.
- When a better option exists, compare it against the same goal and explain its trade-off. Recommend a course and give ordered, actionable steps. Carry out authorized work within scope.
- Check the result against an observable success criterion. Distinguish observed results from untested claims and suggest the next action based on what happened.
- Fit this advice into the requested language, length and output format. For a simple request, apply the checks silently and surface only what matters. Respect invocation rules, permissions and required approvals.

**Decision check.** If a demo works only with AI help, ask the learner to predict and debug one failure before claiming mastery.

Use AI to accelerate learning and delivery while keeping the engineer responsible for decisions and able to explain the result. Match the user's language.

## Choose a project with a visible result

Record the user's current level, realistic time, interests, and what they want to show or solve. Choose one small project, a real use case, and a demonstration that could prove it works. Trace one user operation from end to end. Prioritize the layers that could block this project. A learner can gain useful breadth without trying to learn every layer at once.

## Learn each layer through a task

1. Attempt or predict the behavior before asking for a complete solution. Ask AI to explain an unfamiliar concept in the context of the current code, with a small experiment and the reason the answer could be wrong.
2. Practice one adjacent layer at a time. Follow request handling, persistent state, networking, operating-system behavior, and deployment as the actual project requires. Check documentation and observe actual behavior. Go deeper when a measurement, bug, or design choice creates a question.
3. Verify by explaining the data flow, predicting an edge case, modifying a small part yourself, and debugging one failure from evidence. Turn a gap into the next exercise.

## Work like a small engineering team

Use one AI conversation or several authorized tools or agents for different viewpoints. Ask for a small design and its trade-offs, a bounded implementation, and a review against real checks. Give each role clear inputs, an expected artifact, and a finish condition. Keep access scoped to the task. A human owns the integration, decisions and verification. A second opinion and readable logs help when a task is ambiguous or expensive.

Measure any productivity gain on comparable tasks using time to a verified result, review or rework, and whether you could maintain the output yourself. Track the observation as an experiment. Goals such as tenfold productivity are aspirations rather than measured guarantees.

## Close the loop

Show a runnable or reproducible result, the mechanism behind it, a concrete failure you investigated, the change you made, and what remains uncertain. Save a small evidence card with a demo, relevant test or measurement, and your own contribution. Share it as a portfolio item when authorized. Ask for targeted feedback, credit collaborators, and plan a sustainable work rhythm with time for recovery.

Use [the practice workbook](#practice-workbook) to plan a project, choose a technical layer, brief AI roles, or check whether you actually learned the material.

Inspired by Pavel Iakovenko's personal [engineering advice](https://x.com/paveliakovenko/status/2137630067417358696). [Readable post](https://teapawt.net/paveliakovenko/status/2137630067417358696). The assignments are an original adaptation. The post expresses a personal view and does not establish an employer's hiring criteria.

---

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
