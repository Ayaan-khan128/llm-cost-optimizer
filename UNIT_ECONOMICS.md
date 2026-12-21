# Unit Economics

## 1. Business Model

Meterline would initially operate as a free self-service tool to attract developers and small AI teams. The goal is to demonstrate value through transparent LLM cost analysis before introducing paid features.

Potential revenue streams include:

- **Free tier:** Basic workload analysis and cost comparisons.
- **Pro subscription:** Advanced reports, saved analyses, larger workload limits, and historical comparisons.
- **Team plan:** Shared workspaces, team-level reporting, and centralized cost analysis.
- **Enterprise plan:** Custom integrations, advanced reporting, and dedicated support.

These are proposed monetization options, not currently implemented subscriptions.

## 2. Revenue Assumptions

For an illustrative early-stage model, assume:

- Pro subscription: $19 per month.
- Team subscription: $79 per month.
- 100 paying Pro customers.
- 10 paying Team customers.

Estimated monthly revenue:

| Revenue source | Calculation | Monthly revenue |
|---|---:|---:|
| Pro | 100 × $19 | $1,900 |
| Team | 10 × $79 | $790 |
| **Total** | | **$2,690** |

These figures are hypothetical assumptions, not actual sales or validated willingness to pay.

## 3. Operating Costs

Potential monthly operating expenses include:

- Application hosting and backend infrastructure.
- PostgreSQL database hosting.
- Domain and monitoring services.
- Transactional email delivery.
- LLM API usage for natural-language workload intake.
- Maintenance and support.

For an illustrative scenario, assume:

| Expense | Estimated monthly cost |
|---|---:|
| Application hosting | $25 |
| Database | $19 |
| Domain and monitoring | $10 |
| Email service | $10 |
| LLM API usage | $30 |
| **Total** | **$94** |

These are planning estimates, not vendor quotations or actual expenses. Real costs depend on usage, service plans, and infrastructure choices.

## 4. Illustrative Profitability

Using the assumptions above:

- Monthly revenue: $2,690
- Monthly operating expenses: $94
- Estimated operating surplus: $2,596

This simplified calculation excludes payment processing fees, taxes, salaries, customer acquisition costs, refunds, and other expenses. It should not be interpreted as a forecast.

## 5. Key Unit Economics Metrics

The business should monitor:

- **MRR:** Monthly recurring subscription revenue.
- **CAC:** Customer acquisition cost.
- **LTV:** Estimated lifetime revenue from a customer.
- **Churn:** Percentage of paying customers who cancel.
- **Gross margin:** Revenue remaining after direct service delivery costs.
- **Conversion rate:** Percentage of free users who become paying customers.

For sustainable growth, customer lifetime value should comfortably exceed acquisition cost, while service delivery costs remain controlled.

## 6. Cost Management

Meterline should keep its own operating costs low by:

- Using deterministic backend calculations rather than LLM calls for ordinary cost analysis.
- Calling an LLM only when natural-language intake is requested.
- Applying strict request limits and an initial $5 daily LLM API spending cap.
- Caching suitable non-sensitive results where appropriate.
- Monitoring database and infrastructure usage.

## 7. Conclusion

Meterline has a potentially attractive software subscription model because developers and AI teams face recurring LLM infrastructure expenses. However, the proposed pricing, customer counts, and operating costs require validation.

The next step is to interview prospective users, test willingness to pay, measure actual infrastructure expenses, and revise the assumptions before making financial decisions.