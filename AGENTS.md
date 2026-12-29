# leetcode

This repo houses completed LeetCode solutions. I paste the number, title,
question, solution, and difficulty; you document it and write the explanation.

## File format

- Path: `<EASY|MEDIUM|HARD>/<number>_<PascalCaseTitle>.py`
- Order: question in a `"""` docstring, solution, explanation in a `"""` docstring.
- The explanation covers the approach, then time and space complexity.
- Keep my solution exactly as pasted. If it looks wrong, tell me before committing.

## Commits

- Pasting a problem is my explicit request to commit it. Do not push.
- Make three commits per problem, in this order:
  1. `file for <number>` (question only)
  2. `code for <number>`
  3. `explanation for <number>`
- Never co-author or sign a commit.

## Repeat problems

- Before adding a problem, check whether its number or title already exists in any difficulty directory.
- Replace the existing solution if the new one adds anything meaningful or removes
  redundancy (e.g. unneeded guards, imports, or comments). Otherwise, leave it and tell me why.
- When replacing, update the explanation to match and commit only what changed,
  usually `code for <number>` then `explanation for <number>`.
