# RCA — local model bypass

| Field | Value |
| --- | --- |
| Date | YYYY-MM-DD HH:MM UTC |
| Repo / task | |
| Model | `code-json` @ `http://127.0.0.1:18080/v1` |
| Verdict | `capable` or `fine-tune` |

## Request

What narrow chore was sent (diff summary, log triage, one-file rewrite, rule check, boilerplate, other). Paste the prompt excerpt.

## Local result

What the model returned. Quote the inaccurate part.

## Why this is a bypass

What is wrong: fact, omission, constraint missed, or the task was outside the narrow-chore list.

## Root cause

One of: prompt too vague, context truncated, task needs tools or multi-file state, model knowledge gap, other (name it).

## Decision

- **capable** — this request class stays on the local model. Change (prompt, excerpt size, or task fit):
- **fine-tune** — this request class is not supportable on the current weights. Gap:

## Frontier follow-up

One line on what the frontier agent will do instead. Do not paste a full implementation here.
