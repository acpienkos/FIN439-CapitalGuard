# Purdue GenAI Studio review protocol

## Before the model call

1. Open [Amazon’s Q2 Form 10-Q](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000026/amzn-20260630.htm). Independently trace the six-month investing cash-flow line for acquisitions and other investments, the OpenAI discussion in Note 2 and liquidity MD&A, and the subsequent issuance in Note 5. Record the actual source locator, currency, scale, accounting period, whether cash moved, and the corresponding forecast or equity bridge line. In particular, check whether the same transaction appears both as a commitment and as a later payment. Save the actual check in your own words before AI review.
2. Configure the key and an available model ID in the PowerShell launch environment, following the [README](../README.md) and [Purdue RCAC guide](https://docs.rcac.purdue.edu/services/genai/api/). Never paste the API key into the review form, repository or evidence record.
3. Open Evidence & validation. Read the dated excerpts and exact prompt. Select **Request Purdue GenAI Studio review**. On API failure, send the displayed system and user messages to an approved model and paste the unedited output with the exposed model/tool identity.

## After the call

4. Download the evidence packet, including a rejected result if it is relevant. Verify cited phrases against the original filing and your independent schedule reconciliation. Passage membership and category are guard properties. Interpretation, timing, completeness and impact still need judgment.
5. If the model confuses a cash payment with a commitment, duplicates a transaction, or overstates what the excerpt supports, record precisely what is wrong and whether it affects funding, price references or committee use. Record only a challenge that actually occurred. If the model’s answer survives your challenge, preserve your attempted check and why it held.
6. Select a cited source, record your disposition for each flagged economic event, and download the updated packet. An admitted unresolved item supports **Defer** until staff reconcile the named schedule line and rerun validation. A cleared item leaves the system at **Revise** until independent launch, mandate and funding evidence are reviewed. Neither outcome can bypass investment gates. Finalize the record with model, timestamp, exact prompts, raw output, your source check, finding, and decision effect. Use the approved repository only after excluding secrets and private material.

The designated Locked Changed-Input experiment is separate from this workflow.
