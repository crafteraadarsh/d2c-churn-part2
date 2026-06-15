# Manual Review Cases
## D2C Customer Churn Capstone — Part 2

These are 10 customers where the automated segment assignment alone is insufficient to determine the right retention action. For each, I explain the competing signals and what I would do.

---

## Case 1: CUST00027 — High-Value, 100% Return Rate, Did NOT Churn

**Profile:**
- Segment: High-Value Unhappy
- Monetary (180d): ₹2,128
- Return rate: 100% (every single order returned)
- Ticket count: 1 | Avg sentiment: -0.13
- Sessions (30d): not high | Last visit: 18 days ago
- **Actual churn: 0 (did NOT churn)**

**Why it's not obvious:** A customer who returns every item they buy is clearly not satisfied with the products, yet they continued purchasing. This could mean: (a) they love the shopping experience but have high product expectations, (b) they use products and then return them (return abuse), or (c) they're trying to find the right product for their needs.

**Decision:** Escalate to Customer Success immediately. Identify which products were returned and why. If it's a product-fit issue, recommend alternatives. If it's return abuse, flag for policy review. Do NOT offer a discount until the root cause of returns is understood. The fact that they haven't churned yet is a small window to intervene meaningfully.

---

## Case 2: CUST00042 — High Spend, 6 Tickets, Deeply Negative Sentiment, Did NOT Churn

**Profile:**
- Segment: High-Value Unhappy
- Monetary (180d): ₹4,306 (highest value in this category)
- Ticket count: 6 | Avg sentiment: -0.46
- Return rate: 22%
- Last visit: 14 days ago
- **Actual churn: 0 (did NOT churn)**

**Why it's not obvious:** This is the most extreme case — the customer has lodged 6 complaints with consistently negative sentiment, yet continues to spend ₹4,306 and hasn't churned. This is a "captive advocate" — possibly locked in due to lack of alternatives (rare product category, specific formulation), or genuinely loyal despite frustration.

**Decision:** A dedicated Customer Success Manager should call this customer personally. At ₹4,306 spend, losing them would be a significant hit. Acknowledge their frustration explicitly, offer an apology gift (curated sample set, not a discount), and assign a dedicated contact point for future issues. If sentiment doesn't improve after intervention, escalate to the product team.

---

## Case 3: CUST00057 — At-Risk, Decent Spend, Still Web-Active, DID Churn

**Profile:**
- Segment: At-Risk
- Recency: 136 days (last order in the 180d window)
- Monetary (180d): ₹1,713
- Sessions (30d): 7 | Last visit: 29 days ago
- Ticket count: 0
- **Actual churn: 1 (churned)**

**Why it's not obvious:** This customer is still visiting the site (7 sessions in 30 days, visited 29 days ago) and has spent ₹1,713 in the observation window — not a low-value customer. No complaints, no returns. The churn happened despite apparent engagement.

**Decision:** This customer is in the "consideration phase" — browsing but not converting. The issue is likely pricing, product availability, or a competing offer. I would trigger a **personalised "here's what you've been viewing" email with a limited-time offer** (free shipping or ₹150 off ₹1,200+). The web sessions tell us they're interested — we just need to close the gap. Priority: high.

---

## Case 4: CUST00030 — Champion with Negative Sentiment Tickets, Did NOT Churn

**Profile:**
- Segment: Champions
- Recency: 5 days | Monetary (180d): ₹2,820
- Ticket count: 2 | Avg sentiment: -0.42
- **Actual churn: 0 (did NOT churn)**

**Why it's not obvious:** Champions almost never churn (8% rate), but this customer has filed 2 tickets with notably negative sentiment (-0.42). Are the complaints resolved? Will they churn on the next bad experience?

**Decision:** Do not treat as a standard Champion. Pull the ticket history and ensure both issues are fully resolved. Proactively reach out: "We want to make sure you're happy with the resolution." Retain them in the Champions segment for now, but flag for monitoring. If a third ticket is filed with negative sentiment, escalate immediately. Do not reduce their campaign spend — Champions who feel valued are more resilient.

---

## Case 5: CUST00025 — At-Risk, High Web Sessions, Multiple Tickets, DID Churn

**Profile:**
- Segment: At-Risk
- Recency: 165 days | Monetary (180d): ₹518
- Sessions (30d): 11 (highest in the At-Risk group)
- Ticket count: 3 | Last visit: 29 days ago
- **Actual churn: 1 (churned)**

**Why it's not obvious:** 11 sessions in 30 days is significant engagement — the customer is clearly still thinking about the brand. But 3 tickets + 165 days since last order is a concerning combination. The web activity might be complaint-driven (tracking refund, checking order status) rather than purchase intent.

**Decision:** Check if the 3 tickets are resolved. If any are open or have negative resolution sentiment, the web sessions are almost certainly complaint-related. In that case, resolve the tickets before any marketing outreach — a promotional email mid-complaint will feel tone-deaf. If tickets are resolved, send a tailored win-back offer referencing their preferred category. The high session count makes them worth the spend.

---

## Case 6: CUST00108 — New Customer, Severe Negative Sentiment, DID Churn

**Profile:**
- Segment: New Customers
- Recency: 44 days | Frequency: 1 order
- Ticket count: 1 | Avg sentiment: -0.73 (very negative)
- Sessions (30d): 5
- **Actual churn: 1 (churned)**

**Why it's not obvious:** First-time buyers who have a bad support experience within the first 60 days are extremely unlikely to return. The -0.73 sentiment is one of the worst first impressions in the dataset.

**Decision:** The ticket must be investigated. Was it a damaged item, wrong product, or delayed delivery? If the issue can be resolved with a replacement + apology, there's a small window to turn this around. An immediate personal email from the Customer Success team — not a templated response — is the minimum. If the ticket is already closed and the customer didn't respond, a final goodwill gesture (credit note valid for 30 days) is the last lever. After that, accept the churn. Priority: urgent, time-sensitive.

---

## Case 7: CUST00074 — New Customer, Negative Sentiment, High Sessions, Did NOT Churn

**Profile:**
- Segment: New Customers
- Recency: 7 days (very recent first purchase)
- Ticket count: 1 | Avg sentiment: -0.35
- Sessions (30d): 14 (very active)
- **Actual churn: 0 (did NOT churn)**

**Why it's not obvious:** A new customer with a complaint but very high web activity (14 sessions in 30 days) and a very recent order. Despite the negative ticket, they're clearly engaged.

**Decision:** Do not over-intervene. The sentiment is slightly negative but the engagement is high. Ensure the ticket is resolved and the resolution is communicated warmly. Then let the onboarding journey play out naturally. A/B test: half the similar customers get a proactive "how was your experience?" email; the other half don't. Measure impact on second order conversion. This case shows that a single negative ticket doesn't always predict churn when engagement is high.

---

## Case 8: CUST00026 — Loyal, High Spend, Moderate Return Rate, Did NOT Churn

**Profile:**
- Segment: Loyal Customers
- Recency: 72 days | Monetary (180d): ₹3,561
- Return rate: 33.3% (1 in 3 orders returned)
- Ticket count: 1
- **Actual churn: 0 (did NOT churn)**

**Why it's not obvious:** ₹3,561 in 180 days is high for a Loyal customer (above segment average of ₹1,678). However, a 33% return rate on a high spender means significant logistics cost — every third order is a net negative on margin despite the gross revenue.

**Decision:** Investigate which product categories are being returned. If it's always the same category (e.g., Makeup shades not matching), work with the product team to add better shade matching tools or detailed product descriptions. This customer is worth retaining at a relationship level, but the returns need to be addressed to make the relationship profitable. Don't restrict their purchasing — educate them instead.

---

## Case 9: CUST00123 — High-Value Unhappy, 3 Tickets, Did NOT Churn

**Profile:**
- Segment: High-Value Unhappy
- Monetary (180d): ₹2,118
- Ticket count: 3 | Avg sentiment: -0.47
- Return rate: 16.7%
- Last visit: 23 days ago
- **Actual churn: 0 (did NOT churn)**

**Why it's not obvious:** Three tickets with negative sentiment on a ₹2,118 spender who is still engaging (visited 23 days ago). This customer is complaining regularly but hasn't left yet — similar to CUST00042 but with lower spend.

**Decision:** This customer is at high risk of tipping from "complainer" to "churner" on the next bad experience. Proactive intervention is essential. Customer Success should review all 3 ticket topics. If they share a pattern (e.g., always about product quality), escalate to the product team. Offer a curated "guaranteed satisfaction" bundle from a category with low complaint rates. If the next 30-day window passes with no new ticket, consider them stabilised.

---

## Case 10: CUST00052 — Loyal, High Spend, 33% Return Rate, DID Churn

**Profile:**
- Segment: Loyal Customers
- Recency: 55 days | Monetary (180d): ₹1,821
- Return rate: 33.3%
- Ticket count: 1
- **Actual churn: 1 (churned)**

**Why it's not obvious:** Nearly identical profile to CUST00026 (Case 8) — same segment, similar spend, same return rate — but this customer churned and CUST00026 did not. This illustrates that RFM + return rate alone don't fully determine outcome.

**Decision:** Since they have churned, this becomes a win-back case. The 55-day recency (not yet dormant) combined with previous ₹1,821 spend makes them worth a personalised win-back email within the next 30 days. Reference their past purchases, not a generic promotion. The return pattern suggests a product-fit issue — offer a "best-seller guarantee" or free exchange on next order rather than a discount. If no response within 30 days, pause outreach.

---

## Summary Table

| Customer ID | Segment | Key Tension | Outcome | Action |
|------------|---------|-------------|---------|--------|
| CUST00027 | High-Value Unhappy | 100% returns but still buying | Not churned | CS escalation — find root cause of returns |
| CUST00042 | High-Value Unhappy | 6 complaints but ₹4,306 spend | Not churned | Dedicated CS manager + apology gift |
| CUST00057 | At-Risk | 7 sessions but 136d recency | Churned | Personalised offer targeting browsed products |
| CUST00030 | Champions | 2 negative tickets | Not churned | Confirm resolution + monitor flag |
| CUST00025 | At-Risk | 11 sessions but 3 tickets + 165d recency | Churned | Resolve tickets first, then win-back offer |
| CUST00108 | New Customers | -0.73 sentiment on first experience | Churned | Immediate personal CS outreach + credit |
| CUST00074 | New Customers | -0.35 sentiment but 14 sessions | Not churned | Monitor; don't over-intervene |
| CUST00026 | Loyal | 33% return rate on ₹3,561 spend | Not churned | Product education to reduce returns |
| CUST00123 | High-Value Unhappy | 3 tickets, -0.47 sentiment | Not churned | Proactive review; "guaranteed satisfaction" offer |
| CUST00052 | Loyal | 33% return rate, churned vs similar CUST00026 | Churned | Win-back email: product exchange offer within 30d |
