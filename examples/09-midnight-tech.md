theme: midnight
lang: en
num: on
colors: primary=#38BDF8 secondary=#2DD4BF accent=#FBBF24 surface=#16213A
fonts: heading="Inter" body="Inter"
sizes: title=32 body=18
style: radius=10

# Shipping LedgerAI
AI bookkeeping for small businesses

# Traction
> MRR grew 5× in four quarters with flat CAC
## MRR {.kpi}
$52k
+68% QoQ
## Customers {.kpi}
1,240
+410 this quarter
## Churn {.kpi}
1.8%
target < 2%
@end
```column {title="MRR (k USD)" labels=on legend=none hl=Q4}
,Q1,Q2,Q3,Q4
MRR,10,18,31,52
```

# How a receipt becomes a ledger entry
@defaults
```mermaid
graph LR
A[Upload receipt] --> B[OCR]
B --> C{Confident?}
C -->|yes| D[Post entry]
C -->|no| E[Human review]
E --> D
```
| Path | Receipts | Time to post |
|---|---|---|
| Straight through | 92% | 30 s |
| Human review | 8% | 4 h |
> [!tip] ==92%== of receipts post without a human

# Pricing model
@defaults
```math
\text{LTV} = \frac{\text{ARPA} \times m}{c}
```
## Assumptions
- ARPA = $42 / month
- Gross margin m = 81%
- Monthly churn c = 1.8%
- LTV ≈ ==$1,890==

# API in one call
@noemph 1
{size=20}
```python
from ledgerai import Client

client = Client(api_key="...")
entry = client.receipts.post("receipt.jpg")
print(entry.account, entry.amount)
```
```json
{"account": "Travel", "amount": 42.5, "status": "posted"}
```
> One endpoint, idempotent by receipt hash; webhooks for review results

# Product demo
@defaults
![Receipt upload to posted entry in 20 seconds](assets/demo.mp4)
> Upload a photo, get a posted entry; low-confidence cases go to a review queue. Plays inside PowerPoint (==native video==)
