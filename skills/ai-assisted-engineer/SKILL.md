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

Use [the practice workbook](references/practice-workbook.md) to plan a project, choose a technical layer, brief AI roles, or check whether you actually learned the material.

Inspired by Pavel Iakovenko's personal [engineering advice](https://x.com/paveliakovenko/status/2137630067417358696). [Readable post](https://teapawt.net/paveliakovenko/status/2137630067417358696). The assignments are an original adaptation. The post expresses a personal view and does not establish an employer's hiring criteria.
