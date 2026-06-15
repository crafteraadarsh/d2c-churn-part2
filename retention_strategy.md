# Retention Strategy Report
## D2C Customer Churn Capstone — Part 2: RFM Segmentation

**Snapshot Date:** 2025-09-30 | **Total Customers:** 2,400 | **Overall Churn Rate:** 46.96%

---

## Segmentation Approach

Customers were segmented using three RFM dimensions (Recency, Frequency, Monetary — each scored 1–5) combined with four additional behavioural signals:
- **Support ticket count & sentiment** (last 90 days)
- **Return rate** (lifetime, pre-snapshot)
- **Web/app activity** (sessions, last visit, abandoned carts — last 30 days)
- **Campaign history & CRM manual priority**

Scores were assigned using quintile-based cutoffs (Recency) and value-range bins (Frequency, Monetary). Segments were assigned using a rule-based decision tree that gives priority to high-value and high-risk indicators over RFM scores alone.

---

## Segment Definitions & Retention Actions

### 1. Champions (236 customers — 8% churn rate)

**Who they are:** Recent, frequent, high-spend buyers. Average recency: 21 days, average frequency: 3.8 orders/180d, average spend: ₹2,907. These customers are the core of the business.

**Behavioural signals:** High sessions (7.6/month average), low return rate (7%), moderate ticket count (1.5 avg).

**What to do:**
- **Do not over-discount.** Sending discounts to Champions trains them to wait for deals.
- Enrol in Platinum/Gold loyalty tiers if not already. Exclusive early access to new launches.
- Send personalised product recommendations based on purchase history.
- Invite to brand community, referral programmes, or user-generated content campaigns.

**Expected business value:** Retaining Champions at current spend (₹2,907/180d) is worth ₹548K ARR across 236 customers. Each percentage point of churn here costs ~₹5,500 in annualised revenue.

---

### 2. Loyal Customers (561 customers — 21% churn rate)

**Who they are:** Consistent buyers with moderate recency (41 days) and frequency (2.3 orders/180d). Spend averages ₹1,678/180d. The largest high-value segment.

**Behavioural signals:** Good web activity (6.6 sessions/month), low return rate (7%).

**What to do:**
- Target with **loyalty upgrade offers** — nudge Silver-tier customers toward Gold.
- Send replenishment reminders for repeat product categories (skin care, hair care).
- Offer **free shipping on next order** — low-cost intervention that reduces friction.
- Identify the 21% who will churn and prioritise personalised win-back offers before recency hits 60 days.

**Expected business value:** Loyal Customers collectively spend ~₹941K every 180 days. Reducing churn from 21% to 15% saves ~₹56K per 180-day period.

---

### 3. New Customers (417 customers — 23% churn rate)

**Who they are:** Very recent buyers (recency: 20 days) who have only ordered once. Early lifecycle — the decision to repurchase is still forming.

**Behavioural signals:** Good web sessions (6.5/month), low return rate (8%), low ticket count (0.4).

**What to do:**
- **Welcome journey is critical.** Within 14 days of first order, send onboarding content — how-to guides for their preferred category, skin type tips, etc.
- Offer **10% off second order** — reduces first-to-second order drop-off.
- If first order was a skin care or hair care product, send a usage-check email at Day 21 (before product runs out) to prompt reorder.
- Immediately alert customer service for any New Customer who opens a ticket — this is high-risk for permanent churn.

**Expected business value:** New Customers represent the future pipeline. Converting 10% of the 23% who would otherwise churn adds ~10 customers × ₹734 = ₹7,340 per cohort in immediate revenue, plus long-term LTV.

---

### 4. At-Risk (438 customers — 76% churn rate)

**Who they are:** Used to be good customers (moderate-to-high historical spend of ₹1,182/180d) but recency has stretched to 127 days average. The RFM score is falling — they haven't ordered in 3–6 months.

**Behavioural signals:** Moderate web activity (4.4 sessions/month, last visit 29 days ago average — they're still browsing), 3.5% return rate.

**What to do:**
- **Highest urgency.** 76% of this group will churn — but web activity shows they haven't fully left.
- Send a **personalised win-back campaign** referencing their last purchase category.
- Offer a **₹200 off order ≥ ₹1,000** voucher — enough incentive without being pure discount.
- Trigger after 90 days of recency, not 120+ — the 61–90 day window is the last high-conversion intervention point.
- A/B test campaign formats: email vs. WhatsApp/SMS for this segment.

**Expected business value:** Winning back even 20% of the 438 At-Risk customers (88 customers × ₹1,182 avg) = ₹104K in recovered revenue per 180-day period.

---

### 5. High-Value Unhappy (72 customers — 51% churn rate)

**Who they are:** Significant spenders (₹2,422/180d average — 2nd highest segment) but with elevated complaint rates (1.8 tickets avg), negative average sentiment (-0.18), and high return rates (16%).

**Behavioural signals:** Moderate web activity, but dissatisfied across multiple touchpoints.

**What to do:**
- **Do not send a generic discount.** This segment needs issue resolution first.
- Customer Success should personally reach out to each of the 72 customers to understand their complaint history.
- Offer **replacement/exchange** for returned items rather than a refund, to keep them in the brand.
- After resolution, offer a loyalty upgrade or exclusive bundle — reward patience.
- Tag these customers in CRM so any new ticket triggers an escalation response within 4 hours.

**Expected business value:** If 51% of 72 customers (37 customers × ₹2,422) churn, that's ₹89K in lost spend. Saving even half of them through personalised intervention recovers ₹45K.

---

### 6. Casual Buyers (354 customers — 67% churn rate)

**Who they are:** Low-frequency, low-monetary customers (1 order in 180d, avg ₹588) with moderate recency (90 days). These customers bought once or twice but never developed a habit.

**Behavioural signals:** Moderate web sessions (5.3/month), 6% return rate.

**What to do:**
- **Low campaign budget allocation.** The expected revenue recovery per customer is low.
- For Casual Buyers browsing actively (sessions ≥ 5), send a **category discovery email** — introduce them to categories they haven't tried.
- Do not offer deep discounts — these customers may be price-chasers who won't build habit even with incentives.
- Focus organic-content strategy (blog, social) to re-engage at low cost.

---

### 7. Dormant (320 customers — 91% churn rate)

**Who they are:** Customers who haven't ordered in 244 days on average (some up to 562 days). Near-zero activity in last 180 days and minimal web presence (2.3 sessions/month).

**Behavioural signals:** Last visit avg 48 days ago, sessions very low.

**What to do:**
- Accept that most (91%) will not return. Do not invest significant campaign budget here.
- Send a **single low-cost re-engagement email**: "We miss you — here's what's new."
- If no response within 30 days, mark as churned and remove from active campaign lists.
- Use this segment for **LTV-based analysis**: understand what caused dormancy and apply learnings upstream.

---

### 8. Discount-Sensitive (2 customers — 100% churn rate)

**Who they are:** Customers with decent order frequency but extremely low monetary value, suggesting they only purchase heavily discounted items.

**What to do:** Too small a group to drive strategy. Monitor as the dataset grows. Avoid deep discounts to this profile — they will not become full-price customers.

---

## Campaign Budget Prioritisation

**Scenario:** ₹50,000 monthly retention budget.

| Priority | Segment | Customers | Suggested Spend/Customer | Total | Rationale |
|----------|---------|-----------|--------------------------|-------|-----------|
| 1 | At-Risk | 438 | ₹60 | ₹26,280 | Highest urgency, still recoverable, proven web activity |
| 2 | High-Value Unhappy | 72 | ₹150 (personalised) | ₹10,800 | High monetary value at risk — worth premium intervention |
| 3 | Loyal Customers (at-risk subset) | 100 | ₹60 | ₹6,000 | Protect the base — target only the 21% likely to lapse |
| 4 | New Customers | 417 | ₹15 | ₹6,255 | Cheap onboarding content — high LTV upside |
| 5 | Dormant | 320 | ₹3 | ₹960 | Single low-cost reactivation attempt |
| **Total** | | **1,347** | | **₹50,295** | |

**Champions and Casual Buyers excluded from paid campaigns in this budget.** Champions receive retention through the loyalty programme (existing cost). Casual Buyers have too low an expected recovery value to justify paid outreach.

---

## Key Principles

1. **Recency over everything.** The moment a customer crosses 90 days of inactivity, the intervention cost-effectiveness drops sharply. Trigger campaigns at 60 days.

2. **Resolve before you discount.** Sending a discount code to a customer with an unresolved complaint does not fix the underlying problem. Customer Success and Marketing must coordinate on the High-Value Unhappy segment.

3. **Measure each campaign's uplift.** Hold out 10% of each segment as a control group. Compare churn rates between treated and control to calculate true campaign ROI — not just revenue from customers who received the offer.
