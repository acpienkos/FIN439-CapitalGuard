# Student source-to-model reconciliation

**Status: personally approved for the designated subsequent OpenAI payment.** This is not approval of the final financial or system-use recommendation. It is separate from the Purdue AI review and the Locked Changed-Input experiment.

Primary source: [Amazon Q2 2026 Form 10-Q](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000026/amzn-20260630.htm), Note 2, MD&A and Consolidated Statements of Cash Flows.

## Preliminary student findings

Andrew Pienkos distinguished the $13.7bn paid in Q2, the $28.7bn cumulative payment through June 30 and the subsequent $21.3bn. He identified the Note 2 and MD&A descriptions as the same remaining payment after June 30 and found no exact settlement date in those passages. He independently converted $21.3bn to $21,300m, confirmed its full-year FY2026 forecast treatment, interpreted it as an investing cash outflow, and agreed that the purchase should be kept outside operating FCFF. His open question was what the model's $39,767m line represented and whether it already included part of the subsequent payment.

## Follow-up technical evidence and question

The cash-flow statement shows the acquisitions, non-marketable investments and other net outflow of $39,767m for the six months ended June 30. The payment after that cutoff is separately disclosed. $39,767m + $21,300m = $61,067m of known inputs in the full-year model. This does not assert completeness of second-half activity.

The forecast includes the payment in investing cash flow for funding. Operating FCFF excludes it. The core bridge starts from June 30 cash rather than forecast ending cash and subtracts $21,300m once as a subsequent movement. Holding other bridge inputs constant, $21,300m divided by 10,920.314m diluted shares is approximately $1.95 per share. The $39.05 result is the diagnostic core subtotal. Cash spent bought investment economics, which the core subtotal does not appraise.

The unused strategic asset helper had added $21.3bn above the June 30 private-company balance. Note 2's disclosure creates a conditional overlap risk. If the full amount was already reflected, the helper could overstate its gross illustration by $21.3bn, or about $1.95 per share. There is no confirmed issuer accounting error. A tie-out would need the recognized asset and any matching obligation, settlement treatment, ownership economics and restrictions.

The follow-up asked the student to approve or revise the full-year addition subject to incompleteness, and the cash deduction and withholding of the strategic illustration.

## Final student decisions

- **Approved FY2026 treatment.** $39.767bn of aggregate outflows through June 30 plus $21.300bn of separately disclosed subsequent payment is $61.067bn of known modeled investment spending. The two periods are distinct. This figure is not complete full-year investment spending and may miss additional second-half activity.
- **Approved conservative valuation treatment.** Keep the $21.3bn deduction in the core bridge, suppress the unused strategic asset calculation, and retain $39.05 as a diagnostic core estimate. The investment represents an exchange of cash for investment economics, rather than a $21.3bn economic loss. The student would require an independently defensible methodology, ownership economics, liquidity restrictions and an asset/obligation reconciliation before appraising the position.
- **Implementation.** The unsupported helper and its add-on inputs were removed from active source. The original implementation remains in Git history, including the [published baseline](https://github.com/acpienkos/FIN439-CapitalGuard/blob/e5b678fb948ddc83e51cc68d28c4611e5f3ab67e/coursework/model.py#L143). A core-bridge guard rejects a nonzero nonoperating asset supplement. Neither draft recommendation was approved by this reconciliation.
