theme: none
colors: bg=#FFFFFF fg=#1A2E05 primary=#A3E635 accent=#65A30D
fonts: heading="Poppins" body="Inter"
sizes: title=32 body=18
style: radius=6
lang: en

# GreenRoute Fleet
## Electric delivery vans, 2027 rollout

# Pilot results
> Six months, three depots, no missed deliveries
@noemph defaults
## Cost per km {.kpi}
$0.21
-38% vs diesel
## Uptime {.kpi}
99.2%
target 98%
## CO₂ saved {.kpi}
412 t
per depot per year
@end
```bar {title="Cost per km ($)" labels=on hl=Electric colors=accent}
,Diesel,Electric
Cost,0.34,0.21
```

# Rollout plan
@chevron defaults
## Q1
- Charging at 4 hubs
- Driver training for 60 staff
## Q2
- 120 vans [new]{.badge}
- Two depots switch fully
## Q3
- Night routes
- Grid tariff signed
## Q4
- Full fleet
- Diesel vans retired
> Brand lime stays the fill; text on it and lime text get readable shades by themselves

# Cost per km by month
```line {labels=on legend=bottom hl=Electric colors=#4B5563,accent}
,Jan,Feb,Mar,Apr,May,Jun
Diesel,0.34,0.34,0.35,0.35,0.34,0.34
Electric,0.26,0.24,0.23,0.22,0.21,0.21
```
