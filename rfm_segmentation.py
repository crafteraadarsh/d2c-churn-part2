#!/usr/bin/env python3
"""
Part 2: RFM Segmentation & Retention Strategy
D2C Customer Churn Intelligence Capstone
"""

# ============================================================
# CELL 1: Imports and Setup
# ============================================================
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import os

warnings.filterwarnings('ignore')
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams['figure.dpi'] = 120
plt.rcParams['font.size'] = 11

CHARTS_DIR = "charts"
os.makedirs(CHARTS_DIR, exist_ok=True)

DATA_DIR = "../d2c_data"
SNAPSHOT_DATE = pd.Timestamp("2025-09-30")

print("Setup complete. Snapshot date:", SNAPSHOT_DATE.date())

# ============================================================
# CELL 2: Load Datasets
# ============================================================
customers    = pd.read_csv(f"{DATA_DIR}/customers.csv", parse_dates=["signup_date"])
orders       = pd.read_csv(f"{DATA_DIR}/orders.csv", parse_dates=["order_date"])
support      = pd.read_csv(f"{DATA_DIR}/support_tickets.csv", parse_dates=["ticket_date"])
web_events   = pd.read_csv(f"{DATA_DIR}/web_events_snapshot.csv")
churn_labels = pd.read_csv(f"{DATA_DIR}/churn_labels.csv")
intervention = pd.read_csv(f"{DATA_DIR}/intervention_history.csv")
rfm_snap     = pd.read_csv(f"{DATA_DIR}/rfm_modeling_snapshot.csv")

print("All datasets loaded.")

# ============================================================
# CELL 3: Build RFM Features
# ============================================================
print("\n" + "="*60)
print("BUILDING RFM FEATURES")
print("="*60)

# Pre-snapshot orders only, no DUPs
pre_orders = orders[
    (orders['order_date'] <= SNAPSHOT_DATE) &
    (~orders['order_id'].str.endswith('_DUP', na=False))
].copy()

print(f"Pre-snapshot orders (clean): {len(pre_orders):,}")

# --- RECENCY ---
last_order = pre_orders.groupby('customer_id')['order_date'].max().reset_index()
last_order.columns = ['customer_id', 'last_order_date']
last_order['recency_days'] = (SNAPSHOT_DATE - last_order['last_order_date']).dt.days

# --- FREQUENCY (last 180 days) ---
cutoff_180 = SNAPSHOT_DATE - pd.Timedelta(days=180)
freq_df = pre_orders[pre_orders['order_date'] >= cutoff_180].groupby('customer_id').size().reset_index()
freq_df.columns = ['customer_id', 'frequency_180d']

# --- MONETARY (last 180 days) ---
mon_df = pre_orders[pre_orders['order_date'] >= cutoff_180].groupby('customer_id')['gross_amount'].sum().reset_index()
mon_df.columns = ['customer_id', 'monetary_180d']

# Merge RFM
rfm = customers[['customer_id']].copy()
rfm = rfm.merge(last_order[['customer_id', 'recency_days']], on='customer_id', how='left')
rfm = rfm.merge(freq_df, on='customer_id', how='left')
rfm = rfm.merge(mon_df, on='customer_id', how='left')

# Fill NaN for customers with no orders in 180d window
rfm['frequency_180d'] = rfm['frequency_180d'].fillna(0).astype(int)
rfm['monetary_180d'] = rfm['monetary_180d'].fillna(0)
# If recency_days is NaN, customer never ordered — set to 999 (very dormant)
rfm['recency_days'] = rfm['recency_days'].fillna(999)

print("\nRFM Feature Statistics:")
print(rfm[['recency_days', 'frequency_180d', 'monetary_180d']].describe().round(2).to_string())

# ============================================================
# CELL 4: RFM Scoring (Quintile-based)
# ============================================================
print("\n" + "="*60)
print("RFM SCORING")
print("="*60)

# Score 1-5 (5=best)
# Recency: lower is better → reverse rank
rfm['R_score'] = pd.qcut(rfm['recency_days'], q=5, labels=[5, 4, 3, 2, 1]).astype(int)

# Frequency: higher is better
# Handle zeros by using rank-based approach
rfm['F_score'] = pd.cut(
    rfm['frequency_180d'],
    bins=[-1, 0, 1, 2, 3, 999],
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Monetary: higher is better
rfm['M_score'] = pd.cut(
    rfm['monetary_180d'],
    bins=[-1, 0, 500, 1500, 3000, 999999],
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm['RFM_score'] = rfm['R_score'] + rfm['F_score'] + rfm['M_score']
rfm['RFM_combined'] = rfm['R_score'].astype(str) + rfm['F_score'].astype(str) + rfm['M_score'].astype(str)

print("\nRFM Score Distribution:")
print(rfm['RFM_score'].value_counts().sort_index().to_string())
print(f"\nRFM score range: {rfm['RFM_score'].min()} to {rfm['RFM_score'].max()}")

# ============================================================
# CELL 5: Add Non-RFM Signals
# ============================================================
print("\n" + "="*60)
print("ADDING NON-RFM BEHAVIOURAL SIGNALS")
print("="*60)

# Signal 1: Support ticket count & sentiment
ticket_agg = support.groupby('customer_id').agg(
    ticket_count=('ticket_id', 'count'),
    avg_sentiment=('sentiment_score', 'mean'),
    negative_tickets=('sentiment_score', lambda x: (x < -0.2).sum()),
    reopened_tickets=('reopened', 'sum'),
).reset_index()

# Signal 2: Return rate
return_agg = pre_orders.groupby('customer_id').agg(
    total_orders_all=('order_id', 'count'),
    total_returned=('returned', 'sum'),
).reset_index()
return_agg['return_rate'] = return_agg['total_returned'] / return_agg['total_orders_all']

# Signal 3: Web/App activity
web_signals = web_events[['customer_id', 'sessions_30d', 'last_visit_days_ago',
                            'abandoned_carts_30d', 'email_opens_30d', 'campaign_clicks_30d']].copy()

# Signal 4: Campaign & CRM priority
camp_signals = intervention[['customer_id', 'last_campaign_received',
                               'last_campaign_cost', 'manual_priority_bucket']].copy()

# Merge all signals into RFM
rfm = rfm.merge(ticket_agg, on='customer_id', how='left')
rfm = rfm.merge(return_agg[['customer_id', 'return_rate']], on='customer_id', how='left')
rfm = rfm.merge(web_signals, on='customer_id', how='left')
rfm = rfm.merge(camp_signals, on='customer_id', how='left')
rfm = rfm.merge(customers[['customer_id', 'loyalty_tier', 'age_group',
                              'acquisition_channel', 'preferred_category',
                              'marketing_consent']], on='customer_id', how='left')
rfm = rfm.merge(churn_labels[['customer_id', 'churn_next_60d']], on='customer_id', how='left')

# Fill missing
rfm['ticket_count'] = rfm['ticket_count'].fillna(0)
rfm['negative_tickets'] = rfm['negative_tickets'].fillna(0)
rfm['reopened_tickets'] = rfm['reopened_tickets'].fillna(0)
rfm['return_rate'] = rfm['return_rate'].fillna(0)
rfm['avg_sentiment'] = rfm['avg_sentiment'].fillna(0)

print(f"Master RFM table: {rfm.shape}")
print(f"Columns: {list(rfm.columns)}")

# ============================================================
# CELL 6: Customer Segmentation Logic
# ============================================================
print("\n" + "="*60)
print("CUSTOMER SEGMENTATION")
print("="*60)

def assign_segment(row):
    r, f, m = row['R_score'], row['F_score'], row['M_score']
    rfm_total = r + f + m
    ticket_ct = row['ticket_count']
    neg_sentiment = row['avg_sentiment']
    return_rt = row['return_rate']
    sessions = row['sessions_30d']
    last_visit = row['last_visit_days_ago']
    recency = row['recency_days']

    # Champions: High RFM, recent, frequent buyers
    if r >= 4 and f >= 4 and m >= 4:
        return 'Champions'

    # Loyal Customers: Good recency and frequency, decent monetary
    if r >= 3 and f >= 3 and m >= 3:
        return 'Loyal Customers'

    # High-Value but Unhappy: Good spend but negative support experience
    if m >= 4 and (neg_sentiment < -0.2 or ticket_ct >= 3 or return_rt > 0.4):
        return 'High-Value Unhappy'

    # At-Risk: Used to be good but recency is dropping
    if r <= 2 and (f >= 3 or m >= 3):
        return 'At-Risk'

    # Discount-Sensitive: Frequent buyers but low monetary value, high discount usage
    if f >= 3 and m <= 2:
        return 'Discount-Sensitive'

    # Dormant: Not ordered in 180+ days, very low web activity
    if recency > 180 or (r == 1 and sessions <= 1):
        return 'Dormant'

    # New Customers: Recent but low frequency
    if r >= 4 and f <= 2:
        return 'New Customers'

    # Default: Casual/occasional buyers
    return 'Casual Buyers'

rfm['segment_name'] = rfm.apply(assign_segment, axis=1)

segment_counts = rfm['segment_name'].value_counts()
print("\nSegment Distribution:")
print(segment_counts.to_string())

segment_churn = rfm.groupby('segment_name')['churn_next_60d'].mean() * 100
print("\nChurn Rate by Segment:")
print(segment_churn.sort_values(ascending=False).to_string())

# ============================================================
# CELL 7: Segment Profile Analysis
# ============================================================
print("\n" + "="*60)
print("SEGMENT PROFILES")
print("="*60)

seg_profile = rfm.groupby('segment_name').agg(
    count=('customer_id', 'count'),
    avg_recency=('recency_days', 'mean'),
    avg_frequency=('frequency_180d', 'mean'),
    avg_monetary=('monetary_180d', 'mean'),
    avg_return_rate=('return_rate', 'mean'),
    avg_ticket_count=('ticket_count', 'mean'),
    avg_sessions_30d=('sessions_30d', 'mean'),
    churn_rate=('churn_next_60d', 'mean'),
).round(2)
seg_profile['churn_rate_pct'] = (seg_profile['churn_rate'] * 100).round(1)
print(seg_profile.to_string())

# ============================================================
# CELL 8: Visualizations
# ============================================================

# Chart 1: Segment Distribution
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

colors = {
    'Champions': '#2ecc71',
    'Loyal Customers': '#27ae60',
    'High-Value Unhappy': '#f39c12',
    'At-Risk': '#e74c3c',
    'Discount-Sensitive': '#9b59b6',
    'Dormant': '#7f8c8d',
    'New Customers': '#3498db',
    'Casual Buyers': '#95a5a6',
}
seg_colors = [colors.get(s, '#95a5a6') for s in segment_counts.index]

axes[0].bar(segment_counts.index, segment_counts.values, color=seg_colors, edgecolor='white')
axes[0].set_title('Customer Count by Segment', fontweight='bold')
axes[0].set_ylabel('Number of Customers')
axes[0].tick_params(axis='x', rotation=30)
for i, v in enumerate(segment_counts.values):
    axes[0].text(i, v + 5, str(v), ha='center', fontsize=9)

# Churn rate by segment
churn_sorted = segment_churn.sort_values(ascending=False)
churn_colors = [colors.get(s, '#95a5a6') for s in churn_sorted.index]
axes[1].bar(churn_sorted.index, churn_sorted.values, color=churn_colors, edgecolor='white')
axes[1].axhline(rfm['churn_next_60d'].mean() * 100, color='navy', linestyle='--', label='Overall avg')
axes[1].set_title('Churn Rate by Segment', fontweight='bold')
axes[1].set_ylabel('Churn Rate (%)')
axes[1].tick_params(axis='x', rotation=30)
axes[1].legend()
for i, v in enumerate(churn_sorted.values):
    axes[1].text(i, v + 0.5, f'{v:.1f}%', ha='center', fontsize=9)

plt.suptitle('RFM Segment Overview', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/01_segment_distribution.png", bbox_inches='tight')
plt.close()
print("Chart saved: 01_segment_distribution.png")

# Chart 2: RFM Scatter — Recency vs Monetary coloured by segment
fig, ax = plt.subplots(figsize=(14, 8))
for seg, grp in rfm.groupby('segment_name'):
    ax.scatter(grp['recency_days'].clip(upper=400), grp['monetary_180d'].clip(upper=10000),
               label=seg, alpha=0.6, s=40, color=colors.get(seg, '#95a5a6'))
ax.set_xlabel('Recency (Days Since Last Order)')
ax.set_ylabel('Monetary Value — Last 180d (₹)')
ax.set_title('RFM Segment Map: Recency vs Monetary Value', fontweight='bold')
ax.legend(bbox_to_anchor=(1.01, 1), loc='upper left')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/02_rfm_scatter.png", bbox_inches='tight')
plt.close()
print("Chart saved: 02_rfm_scatter.png")

# Chart 3: Segment profile heatmap
profile_for_heatmap = seg_profile[['avg_recency', 'avg_frequency', 'avg_monetary',
                                    'avg_return_rate', 'avg_ticket_count', 'avg_sessions_30d', 'churn_rate_pct']]
profile_norm = (profile_for_heatmap - profile_for_heatmap.min()) / (profile_for_heatmap.max() - profile_for_heatmap.min() + 1e-9)

fig, ax = plt.subplots(figsize=(14, 6))
sns.heatmap(profile_norm.T, annot=profile_for_heatmap.T.round(1),
            fmt='g', cmap='RdYlGn_r', ax=ax, linewidths=0.5, cbar_kws={'label': 'Normalised Value'})
ax.set_title('Segment Feature Heatmap (normalised)', fontweight='bold')
ax.set_xlabel('Segment')
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/03_segment_heatmap.png", bbox_inches='tight')
plt.close()
print("Chart saved: 03_segment_heatmap.png")

# Chart 4: RFM score distribution by segment
fig, ax = plt.subplots(figsize=(14, 6))
seg_order = rfm.groupby('segment_name')['RFM_score'].median().sort_values(ascending=False).index
rfm_plot = rfm.copy()
rfm_plot['RFM_score'] = rfm_plot['RFM_score'].astype(float)
seg_data = [rfm_plot[rfm_plot['segment_name'] == s]['RFM_score'].values for s in seg_order]
bp = ax.boxplot(seg_data, labels=seg_order, patch_artist=True,
                boxprops=dict(facecolor='steelblue', alpha=0.7))
ax.set_title('RFM Score Distribution by Segment', fontweight='bold')
ax.set_ylabel('RFM Score (3–15)')
ax.tick_params(axis='x', rotation=30)
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/04_rfm_score_by_segment.png", bbox_inches='tight')
plt.close()
print("Chart saved: 04_rfm_score_by_segment.png")

# Chart 5: Non-RFM signals by segment
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

rfm.groupby('segment_name')['ticket_count'].mean().sort_values(ascending=False).plot.bar(
    ax=axes[0], color='#e67e22', edgecolor='white')
axes[0].set_title('Avg Support Tickets by Segment', fontweight='bold')
axes[0].set_ylabel('Avg Ticket Count')
axes[0].tick_params(axis='x', rotation=30)

rfm.groupby('segment_name')['return_rate'].mean().sort_values(ascending=False).plot.bar(
    ax=axes[1], color='#e74c3c', edgecolor='white')
axes[1].set_title('Avg Return Rate by Segment', fontweight='bold')
axes[1].set_ylabel('Return Rate')
axes[1].tick_params(axis='x', rotation=30)

rfm.groupby('segment_name')['sessions_30d'].mean().sort_values(ascending=False).plot.bar(
    ax=axes[2], color='#3498db', edgecolor='white')
axes[2].set_title('Avg Sessions (30d) by Segment', fontweight='bold')
axes[2].set_ylabel('Avg Sessions')
axes[2].tick_params(axis='x', rotation=30)

plt.suptitle('Non-RFM Signals by Segment', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig(f"{CHARTS_DIR}/05_non_rfm_signals.png", bbox_inches='tight')
plt.close()
print("Chart saved: 05_non_rfm_signals.png")

# ============================================================
# CELL 9: Export segments.csv
# ============================================================
print("\n" + "="*60)
print("EXPORTING SEGMENTS")
print("="*60)

segments_out = rfm[[
    'customer_id', 'segment_name',
    'recency_days', 'frequency_180d', 'monetary_180d',
    'R_score', 'F_score', 'M_score', 'RFM_score',
    'return_rate', 'ticket_count', 'avg_sentiment',
    'sessions_30d', 'last_visit_days_ago',
    'last_campaign_received', 'manual_priority_bucket',
    'loyalty_tier', 'churn_next_60d',
]].copy()

segments_out.to_csv("segments.csv", index=False)
print(f"Exported {len(segments_out)} rows to segments.csv")
print(f"\nSegment counts:")
print(segments_out['segment_name'].value_counts().to_string())

# ============================================================
# CELL 10: Manual Review Cases
# ============================================================
print("\n" + "="*60)
print("IDENTIFYING MANUAL REVIEW CASES")
print("="*60)

# Case 1: High-Value Unhappy customers — keep or let go?
high_val_unhappy = rfm[(rfm['segment_name'] == 'High-Value Unhappy')].head(3)
print("\nHigh-Value Unhappy examples:")
print(high_val_unhappy[['customer_id', 'monetary_180d', 'ticket_count', 'avg_sentiment', 'return_rate', 'churn_next_60d']].to_string())

# Case 2: Discount-Sensitive champions — are they really loyal?
disc_sens = rfm[(rfm['segment_name'] == 'Discount-Sensitive')].sort_values('frequency_180d', ascending=False).head(3)
print("\nDiscount-Sensitive examples (high frequency, low value):")
print(disc_sens[['customer_id', 'frequency_180d', 'monetary_180d', 'return_rate', 'churn_next_60d']].to_string())

# Case 3: At-Risk customers with good web activity
at_risk_active = rfm[(rfm['segment_name'] == 'At-Risk') & (rfm['sessions_30d'] >= 5)].head(3)
print("\nAt-Risk but web-active customers:")
print(at_risk_active[['customer_id', 'recency_days', 'monetary_180d', 'sessions_30d', 'last_visit_days_ago', 'churn_next_60d']].to_string())

# Case 4: New customers with immediate complaint
new_with_ticket = rfm[(rfm['segment_name'] == 'New Customers') & (rfm['ticket_count'] > 0)].head(3)
print("\nNew customers who already raised support tickets:")
print(new_with_ticket[['customer_id', 'recency_days', 'frequency_180d', 'ticket_count', 'avg_sentiment', 'churn_next_60d']].to_string())

print("\nAll analysis complete. segments.csv exported.")
