# Friction Log: Week 12 STEM — How Apps Stay Up When a Data Centre Goes Down

**Topic:** System design — availability zones, replication and failover  
**Video:** [beat_sheet.json](beat_sheet.json) · [README.md](README.md)  
**Report Week:** Dec 7 to Dec 13, 2026

---

## 1. Focus of the week

- A STEM explainer for a general audience: how apps keep working when a whole data centre fails.
- Covering regions and availability zones, stateless app copies, synchronous vs asynchronous replication, health checks and failover (load balancer, DNS, replica promotion), active-passive vs active-active, and RTO/RPO.
- Producing it in 16:9 and native 9:16 with the Brutalist toolkit, and fact-checking each claim against cloud provider documentation ([FACTCHECK.md](FACTCHECK.md), [SOURCES.md](SOURCES.md)).

## 2. What was tried, and what was expected

- **One core idea:** "never keep only one copy, and move traffic away from the broken one". Expectation: every later step (zones, replication, failover) would read as a consequence of that one idea.
- **Easy before hard:** copying the app (stateless) before copying the data. Expectation: the contrast would make it clear why data is the difficult part.
- **Sync vs async as "safe or fast".** Expectation: a plain trade-off would carry the concept without database jargon.
- **A restaurant-chain analogy:** kitchens as zones, photocopied recipe book as replicated data. Expectation: it would make replication lag intuitive (the copy may miss the last order).

## 3. Points of resistance, and next steps taken

### The analogy did not fit on text cards
- **Resistance:** the restaurant-chain analogy needs a picture. Squeezed onto text cards next to the technical rows, it crowded them.
- **Next step:** kept the technical cards clean and recorded the analogy in [PEDAGOGY.md](PEDAGOGY.md) as a candidate visual for a later cut.

### "Every few seconds" depends on configuration
- **Resistance:** health-check intervals are configurable. For example, AWS load balancers allow 5–300 seconds, with a default of 30 s for Application Load Balancers.
- **Next step:** kept "every few seconds" as a common setting and noted the real range in the fact-check.

### Keeping the real-world note general
- **Resistance:** naming a specific outage would need a specific, dated source and could date the video.
- **Next step:** kept it general ("when a big cloud region has an outage…"), as the brief asked.
  

**Evidence:** [beat_sheet.json](beat_sheet.json) · [FACTCHECK.md](FACTCHECK.md) · [SOURCES.md](SOURCES.md)
