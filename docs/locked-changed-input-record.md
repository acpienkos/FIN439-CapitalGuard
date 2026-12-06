# Locked Changed-Input Record

## Pre-run lock and execution

- Student-owned [original prediction](https://github.com/acpienkos/FIN439-CapitalGuard/blob/1c34b3bb15e4ff1db9adc47e8fe700bb72197722/docs/locked-prediction.md). [Prediction commit](https://github.com/acpienkos/FIN439-CapitalGuard/commit/1c34b3bb15e4ff1db9adc47e8fe700bb72197722), committed at 2026-12-06 02:44:57 UTC and anonymously verified at 02:45:13 UTC before execution. Code baseline `1db920450ae6df89763811161e41ab9d760f6a3b`.
- The student reported independent authorship. Codex explained available controls and baseline values, transcribed and published the prediction verbatim, then operated the deterministic local model after the student's explicit post-lock authorization. This is not a claim that the student executed the model unaided.
- The run used a fresh Git export of the prediction commit. Scenario **Base**, AWS growth shift **0 → +5 percentage points**, gross margin shift **0 pp**, and FY2027–30 capex shift **0%**. The forecast, mandate and other inputs were held constant. No model inputs were repaired and no Purdue API call was made.
- Changed run began **2026-12-06 02:46:35.701801 UTC**. The [execution record](evidence/locked-execution.json) retains timestamps, exact inputs and SHA-256 values for all runs. [Baseline](evidence/locked-before.json) · [Changed](evidence/locked-after.json) · [Restored](evidence/locked-restored.json). The restored file reproduced the baseline byte for byte.

## Observed results

| Output | Base | AWS growth +5 pp |
|---|---:|---:|
| FY2026 ending cash | $31.78bn | $33.38bn |
| FY2027 ending cash | $25.00bn | $25.00bn |
| FY2028 ending cash | $13.82bn | $25.00bn |
| FY2029 ending cash | $21.03bn | $30.29bn |
| FY2030 ending cash | $45.82bn | $88.03bn |
| Minimum cash floor | $25.00bn | $25.00bn |
| Worst funding headroom | −$11.18bn | $0.00bn |
| Trough | FY2028 | FY2028 reported. FY2027 also reaches the floor within numerical tolerance. |
| Diagnostic core DCF per share | $39.05 | $51.05 |
| Funding eligibility | Fail | Pass |
| Overall investment eligibility | Fail | Fail |
| Illustrative direct sizing ceiling | 3.33% | 3.33% |
| Recommended new direct AMZN allocation | 0% | 0% |

The forecast compounds higher AWS revenue into group sales with the selected margin and capex schedules unchanged. FY2028 signed operating FCFF goes from −$22.04bn to −$15.05bn. The changed FY2028 path still draws $13.68bn on the modeled revolver and reaches the floor without a cushion. The valuation and verified portfolio-evidence gates remain closed. This sensitivity does not establish actual financing access, an investable valuation or relative sensitivity versus changing controls that were not tested.

## Prediction assessment

| Locked expectation | Assessment |
|---|---|
| Headroom improves materially | Correct on direction and materiality. The supporting expectation that the shortfall would persist was incorrect. |
| Diagnostic DCF increases meaningfully | Correct. It increased by $12.00 per share. |
| Minimum cash floor rises | Incorrect. The floor is a fixed policy input. |
| Overall investment eligibility remains Fail | Correct. Valuation and portfolio evidence still block purchase. |
| New direct allocation remains 0% | Correct. The unchanged arithmetic sizing ceiling cannot bypass those gates. |

## Student reflection, as submitted

> I was somewhat surprised that a 5 percentage point increase in AWS growth completely eliminated the modeled funding shortfall. I expected funding headroom to improve significantly, but I did not expect the improvement to be large enough to move the worst headroom from −$11.18 billion to $0.00 billion. That said, having no additional cash cushion does concern me because the scenario only just meets the minimum requirement and still depends on revolver borrowing during FY2028.
>
> I now understand that the $25 billion cash floor is a fixed policy constraint rather than an outcome that changes with financial performance. Stronger AWS growth increased projected cash generation and year-end cash balances, but it did not change the minimum cash level required under the funding policy.
>
> I agree that clearing the funding gate alone is insufficient to justify purchasing Amazon shares. The experiment shows that stronger operating performance can improve funding capacity and valuation, but the investment decision should still depend on satisfying all eligibility criteria, including the valuation and portfolio-evidence requirements.

The student later approved both committee decisions separately: 0% new direct AMZN exposure and Revise before committee use. The personal reflection above remains verbatim and the pre-run prediction was not modified. The approved decisions and conditions are recorded in the [decision memo](decision-memo.md).
