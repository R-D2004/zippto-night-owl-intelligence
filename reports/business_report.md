# Zippto | Night Owl Intelligence

## 1. Executive Summary

Night Owl was evaluated to determine whether overnight delivery
should be continued, optimized, expanded or discontinued.

The analysis identifies strong customer adoption and repeat
purchasing, but negative overnight contribution margins under
the current operating model.

Recommendation: Continue selectively, optimize unit economics,
and avoid unconditional expansion.

## 2. Data Preparation

- Raw records: 340,249
- Final delivered orders: 316,981
- Duplicate records removed: 3,702
- Raw UTC timestamp records: 102,224
- Analysis coverage: 16 weeks
- Post-launch evaluation: 56 operating nights
- Night delivery window: 00:00-04:00 IST

Data preparation included duplicate removal, timestamp
standardization, city normalization, test order exclusion,
delivered-order filtering and refund reconciliation.

## 3. Demand and City Performance

Night orders account for 16.89% of post-launch demand,
representing 29,343 delivered orders.

Post-launch net GMV ranking:

| Rank | City | Net GMV (INR) |
|---|---|---:|
| 1 | Bengaluru | 32,123,771.74 |
| 2 | Mumbai | 29,164,027.49 |
| 3 | Gurugram | 17,017,372.66 |
| 4 | Hyderabad | 16,815,852.52 |

Bengaluru and Mumbai represent the strongest overall
commercial markets by net GMV.

## 4. Customer Behaviour

| Metric | Night | Day |
|---|---:|---:|
| Average order value (INR) | 475.08 | 575.30 |
| Repeat purchase rate | 85.72% | 80.21% |
| Refund rate | 2.72% | 1.81% |

Night customers demonstrate strong repeat purchasing,
despite lower basket values and higher refund rates.

## 5. Delivery Efficiency

Night on-time delivery reaches 80.31%, compared with
66.58% during daytime operations.

This represents a 13.73 percentage-point advantage.

Operational improvements should focus on preserving
delivery reliability while reducing refund-related losses.

## 6. Profitability and Break-Even

| Metric | Night | Day |
|---|---:|---:|
| Contribution margin per order (INR) | -21.52 | 97.17 |

Night operations generated an approximate contribution
loss of INR 6.32 lakh during the evaluation period.

The profitability model includes:

- Gross margin on goods: 22%
- Packaging cost: INR 7 per order
- Hour-specific rider costs
- Fixed night store cost: INR 2,300 per store-night
- All 896 store-night combinations, including zero-order nights

Total fixed night operating costs were INR 2,060,800.

The supplied cost-sheet revenue definition is used without
an additional refund deduction. Refunds are accounted for
separately in net GMV and refund-rate calculations.

Hyderabad recorded the weakest night contribution margin
at INR -52.14 per order.

### City-Level Break-Even Readiness

| City | Current orders/store/night | Required | Readiness |
|---|---:|---:|---:|
| Bengaluru | 44.96 | 47 | 95.6% |
| Mumbai | 40.06 | 48 | 83.5% |
| Hyderabad | 22.59 | 47 | 48.1% |
| Gurugram | 23.39 | 49 | 47.7% |

## 7. Free-Delivery Experiment

The experiment included 42,000 assigned customers.

| Metric | Control | Free Delivery |
|---|---:|---:|
| Assigned customers | 20,902 | 21,098 |
| Night orders | 13,589 | 15,754 |
| Orders per assigned user | 0.6501 | 0.7467 |
| Contribution per assigned user (INR) | 40.30 | 27.82 |

### Statistical Findings

- Order frequency lift: 14.85%
- Order frequency p-value: 1.66e-10
- Purchase conversion lift: 0.35 percentage points
- Conversion p-value: 0.3773
- Average order value lift: approximately INR 0.99
- AOV p-value: 0.7081
- Contribution margin per user change: -30.96%
- Financial treatment p-value: 5.50e-48

The treatment significantly increased order frequency,
but did not significantly improve conversion or basket value.

Contribution margin per assigned customer declined
significantly, even before shared fixed store costs.

### Novelty Effect

Weekly order-frequency lift declined from approximately
36.57% in the first week to -0.03% in the final week.

This exploratory analysis suggests that the initial
promotional response weakened over time.

The early-versus-late comparison is exploratory rather
than a pre-specified confirmatory test.

## 8. Strategic Recommendations

### Bengaluru: Optimize and Continue

Prioritize basket-value improvement, rider utilization
and targeted promotions. Bengaluru is closest to break-even.

### Mumbai: Continue Conditionally

Maintain operations while improving demand density and
monitoring contribution margin against break-even targets.

### Hyderabad: Reassess

Review store coverage, operating costs and demand density.
Avoid expansion until unit economics improve.

### Gurugram: Reassess

Consider selective store consolidation and operational
restructuring before committing additional investment.

### Promotion Strategy

Avoid permanent blanket free delivery.

Test minimum-basket thresholds, targeted customer incentives
and limited-duration promotions using contribution margin
per assigned customer as a primary commercial guardrail.

## 9. Limitations

- Results cover eight post-launch weeks.
- Break-even estimates assume the modeled cost structure.
- Contribution margin is not equivalent to full company profit.
- Daytime fixed store costs are not supplied or allocated.
- Experimental financial comparisons exclude shared fixed costs.
- Novelty-effect findings require further validation.
- Future performance may differ from historical observations.

## 10. Conclusion

Night Owl demonstrates meaningful customer demand,
strong repeat purchasing and reliable delivery performance.

However, demand growth alone does not establish
commercial sustainability.

Zippto should prioritize profitable growth, city-specific
optimization and disciplined experimentation before expansion.

## Supporting Evidence

- outputs/business_answers.csv
- outputs/data_cleaning_audit.csv
- outputs/summaries/
- notebooks/01_data_cleaning.ipynb
- notebooks/02_business_analysis.ipynb
- notebooks/03_exploratory_analysis.ipynb
- Interactive Streamlit dashboard

