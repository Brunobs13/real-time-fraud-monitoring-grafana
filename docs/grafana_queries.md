# Grafana Query Reference

## Rejected Transactions Count

```sql
SELECT COUNT(*) AS rejected_count
FROM banking_data
WHERE decision = 'Rejected';
```

Visualization: Stat

## Approved Transactions Count

```sql
SELECT COUNT(*) AS approved_count
FROM banking_data
WHERE decision = 'Approved';
```

Visualization: Stat

## Total Approved Amount

```sql
SELECT COALESCE(SUM(amount), 0) AS total_approved_amount
FROM banking_data
WHERE decision = 'Approved';
```

Visualization: Stat

## Total Rejected Amount

```sql
SELECT COALESCE(SUM(amount), 0) AS total_rejected_amount
FROM banking_data
WHERE decision = 'Rejected';
```

Visualization: Stat

## Transaction Types Distribution

```sql
SELECT trans_type, COUNT(*) AS transaction_count
FROM banking_data
GROUP BY trans_type
ORDER BY transaction_count DESC;
```

Visualization: Pie chart

## Rules Triggered Distribution

```sql
SELECT rules_triggered, COUNT(*) AS rule_count
FROM banking_data
GROUP BY rules_triggered
ORDER BY rule_count DESC;
```

Visualization: Bar chart

## Blacklisted Account Activity

```sql
SELECT account_id, COUNT(*) AS blacklisted_transactions
FROM banking_data
WHERE account_blacklisted = TRUE
GROUP BY account_id
ORDER BY blacklisted_transactions DESC
LIMIT 20;
```

Visualization: Bar chart
