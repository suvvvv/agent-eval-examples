# agent-eval-examples

Small, runnable examples of one idea: **plant realistic mistakes in an AI agent's output, check whether your evals notice, and then grade the evals themselves.** A check that never sees a wrong answer can't tell you it would catch one.

Each example is a few short Python files with no dependencies. Run `python3 mutate.py` in its folder.

| Example | The agent's output | Shallow check | Real check | What grading the check shows |
|---|---|---|---|---|
| [erp-config-approval](erp-config-approval) | a procure-to-pay approval policy | 0/7 | 7/7 boundary scenarios | drop the exact-boundary orders and 2 mistakes ship |
| [video-timeline-lint](video-timeline-lint) | a 30-second edit of an interview | 0/8 | 8/8 timeline linter | loosen sync to 5 frames and 2 mistakes ship |
| [feedback-tagging](feedback-tagging) | theme tags on customer feedback | 0/6 at 95-97.5% accuracy | 6/6 decision eval | drop the negation slice and 2 mistakes ship |
| [team-digest-agent](team-digest-agent) | a weekly team digest and its tool calls | 0/6 | 6/6 assertions + tool grant | a forbidden-field rule lets a nested "Due Date" write through; a tool grant doesn't |

The data in every example is synthetic and small on purpose.

The same idea, applied to AI coding benchmarks, is [taskvet](https://github.com/suvvvv/taskvet): it plants small bugs in each task's reference solution and shows which ones the tests never catch.
