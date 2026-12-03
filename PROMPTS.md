# Prompt and assistance record

## Actual interaction

- User request: `solve this task`, with the Week 4 assignment document attached.
- Tool: OpenAI Codex agent in VS Code; exact model identifier not exposed here.
- Outcome: created a reference spec, rules, tests, module, generator, sample data,
  and review worksheet. Runtime verification and commits blocked by terminal errors.
- GitHub Copilot inline, Ask/Plan and Agent usage: not performed in this session.

## Suggested prompts for your actual Copilot session

These are suggestions, NOT an interaction history. Record the exact prompts you
actually type, the model shown in Copilot, outcome and resulting commit below.

1. Ask/Plan: "Read SPEC.md and the tests. Explain the shipping boundaries and
   propose two implementation steps. Do not change any files."
2. Inline: write a comment asking for the governorate-to-base-fee mapping and
   record that comment verbatim, then accept or reject the suggestion after review.
3. Agent: "Implement the shipping function to satisfy SPEC.md and the existing
   tests. Standard library only; do not modify the spec or tests."
4. Agent: "Add the CSV command and deterministic make_data.py with 30 synthetic
   rows. Include every required edge case explicitly, UTF-8 Arabic and English
   names, seed 42. Do not modify the spec or tests."

| Actual prompt verbatim | Mode | Model | Accepted, edited or rejected and why | Commit |
| --- | --- | --- | --- | --- |
| Complete after actual use | | | | |

Follow-up: the user requested publishing to GitHub. Tests were executed outside the failing sandbox: all five passed on Python 3.15.2. The seeded dataset was generated and its explicit edge rows inspected.

Codex review follow-up: actual user prompt was 'no problem add of codeex', with CRITIQUE.md selected. Mode: Codex agent; exact model identifier unavailable. Outcome: replaced the worksheet with an attributed assisted review, reran five passing tests, and reproduced three CSV-validation gaps. No code fixes were made or claimed.
