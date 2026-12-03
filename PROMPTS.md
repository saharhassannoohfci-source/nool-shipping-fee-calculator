# Prompt log

Tool: OpenAI Codex agent in VS Code. Exact model identifier was not exposed. The prompts below used agent mode. GitHub Copilot inline, Ask and Plan modes were not used.

| Prompt | Outcome |
| --- | --- |
| `solve this task` with the assignment document | Created the specification, rules, tests, calculator, generator, dataset and documentation. |
| Git remote, branch and push commands supplied by the user | Ran all five tests successfully, generated the dataset, committed the files and pushed main. |
| Submission checklist supplied by the user | Confirmed included files and remaining review work. |
| `no problem add of codeex` | Added a code review, reran five passing tests and reproduced three CSV-validation gaps. No calculator fixes were made. |
| `i don't need pherphas like this"Add Codex reference calculator and reproducible sample data"` | Proposed a neutral commit message. |
| `yes` followed by `to all sentences like this` | Applied neutral documentation and commit wording; retained a concise attribution note. |

The three additional review probes are recorded in CRITIQUE.md. They are not yet automated regression tests.
