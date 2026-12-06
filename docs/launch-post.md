# CapitalGuard — When a promising stock still fails the portfolio test

*Launch draft*

OpenAI Codex assisted with design, implementation and validation. Purdue GenAI Studio is the configured filing review service. Andrew Pienkos owns the final analysis and decision after personal review.

For education only. This is not investment advice.

A compelling equity story can get a security onto a research list. It takes a different set of answers to get it into a portfolio. Can the company fund the operating plan behind that story? Is the valuation evidence strong enough to support a purchase range? How much exposure does the investor already own through a fund? What would a loss on the position do to the portfolio? CapitalGuard puts those questions on a single decision path.

## Start with cash

The demonstration revisits Amazon using a September 10, 2026 retrospective decision cutoff. The forecasting engine follows revenue, margins, working capital, capital spending and financing through five fiscal years. An analyst can compare three named scenarios or adjust AWS growth, gross margin and future cash capex. The dashboard shows when cash falls below the modeled operating floor and makes the assumptions behind each scenario visible.

In the inherited base scenario, FY2028 year-end cash is projected to fall $11.18 billion below the modeled floor. That gap depends on the forecast, the analyst's operating cash buffer and access to financing. Lowering the modeled cash floor to $15 billion narrows the gap to $1.18 billion. Removing the assumed FY2027 term issuance widens it to $35.74 billion. Removing both that issuance and modeled revolver draws widens it to $50.44 billion. None of these scenarios establishes actual distress or predicts default. It still matters to a committee deciding whether an analyst has justified purchasing the equity under this policy. By connecting the gap directly to portfolio eligibility, the application shows where an assumption about corporate finance becomes a constraint on an investment decision.

## Understand what the valuation is measuring

The core DCF comes to $39.05 per share against a historical reference price of $251.89. That comparison raises a question about scope. The core calculation does not contain a complete net appraisal of strategic assets and related claims. Terminal cash flow also accounts for more than 100% of operating enterprise value, because the explicit forecast cash flows have a negative present value. That arithmetic makes the transition to mature reinvestment particularly important.

Microsoft and Walmart provide useful comparison points from different parts of Amazon’s business. Their multiples reflect different business mixes, accounting periods and profitability. CapitalGuard displays those references alongside the DCF so the analyst can ask what drives the disagreement. The demonstration leaves the investable range unresolved.

## Price the risk in portfolio terms

I approved the hypothetical $100,000 portfolio, five-year minimum and cash-funded direct sleeve as classroom policies. The holdings and stress are illustrative. The case holds a synthetic 85% broad-fund sleeve with 4% Amazon exposure inside the fund, implying 3.40% embedded exposure in the entire portfolio. That existing exposure counts toward the aggregate cap. The cash reserve also limits how much the portfolio can add.

At a 30% assumed Amazon decline, a 5% direct weight would cost 1.5% of portfolio value on that position alone. Dividing the 1% direct loss budget by the stress produces an illustrative maximum of 3.33%. The modeled decision still allows zero direct exposure because the funding and valuation gates fail and the portfolio evidence is synthetic. The lesson transfers to other issuers. A sizing calculation only becomes actionable after the inputs and policy conditions clear review.

## Give the analyst something concrete to verify

Filings often describe the same event in several places. A contractual commitment, a payment before quarter-end and a payment after quarter-end can affect the funding schedule differently. CapitalGuard asks a generative model to connect dated passages, quote the relevant language and identify where an analyst could double-count an amount. The application validates those citations and flags duplicate events, and the analyst records a disposition against the source. A flagged issue can defer committee use. Financial inputs and allocation limits remain governed by the source ledger and deterministic checks.

The validation approach includes an external teaching case and a deliberate contradiction. The DCF reproduces the hand-calculated Exxon enterprise and equity values from published classroom inputs. A fictional attractive valuation paired with negative cash headroom shows that the portfolio gate actually blocks the trade. Readers can run the application offline and inspect the executed case before deciding how much weight to give it.

## Give the committee two decisions

The working financial recommendation is to leave direct Amazon exposure at zero and reopen the question after financing, valuation and portfolio evidence improve. The separate system-use recommendation is to revise before approval. A credible committee tool should make that distinction visible. The underwriting question is whether the evidence clears the portfolio policy. The governance question is whether someone else can reproduce the analysis, challenge it and understand when it fails. Both need a defensible answer before the committee relies on the result.
