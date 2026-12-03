# Personal review worksheet — not a completed critique

The assignment explicitly requires your own review of actual Copilot output.
The implementation in this folder was prepared by Codex. No Copilot defects,
passing test runs, or original/fix commit pairs are claimed here. Replace this
worksheet with your review after completing the real Copilot workflow.

## 1. What Copilot got right

Record at least two findings. For each, cite the generated code commit, the test
or command you actually ran, and the observed result.

| Finding | Code and commit | Command/test | Observed evidence |
| --- | --- | --- | --- |
| Finding 1 | | | |
| Finding 2 | | | |

## 2. What Copilot got wrong

Record at least three actual problems, including one plausible implementation
that produced a wrong result. For each, include all fields below. Do not present
the investigation ideas below as observed defects.

| Field | Problem 1 | Problem 2 | Problem 3 |
| --- | --- | --- | --- |
| Problem | | | |
| Exact code and original commit | | | |
| Reproducing input | | | |
| Expected result | | | |
| Actual result | | | |
| How I found it | | | |
| Why it matters for Nool | | | |

Useful investigation inputs: 2.01 and 3.01 kg reveal rounding down; 1500.00 EGP
reveals a strict greater-than comparison; `  gIzA  ` reveals normalization bugs;
an unknown place or zero weight with a free order reveals validation bypass;
UTF-8 BOM and Arabic data reveal file-reading assumptions. Each is only a
candidate until you reproduce a failure in the actual generated version.

## 3. What I changed

| Every change | Problem number/reason | Verification and observed result | Fix commit |
| --- | --- | --- | --- |
| Complete after review | | | |

Spec/test changes after implementation began: none made by Codex in this session.
Add any changes you make, with the reason; preserve the distinction between
changing a requirement and fixing code that violates it.

## 4. Reflection

Write 3–5 lines yourself. Explain which work you would trust Copilot with next
time, which decisions need manual review, and one exact sentence you would add
to the specification or rules to prevent an observed mistake.
