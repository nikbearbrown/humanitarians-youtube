# PEDAGOGY — data-centre-failover

**Audience:** general, no engineering background.

**Goal:** the viewer can explain in one sentence why apps survive a data-centre outage: never one copy, plus traffic is moved around failures automatically. They also know the two numbers (RTO, RPO) engineers trade off.

**Order and why:**
1. **Hook (B00):** a familiar surprise (the whole building is dark, yet the apps work) opens the question in the first seconds.
2. **Regions and zones (B01):** where the copies live comes before what is copied. "Own power, cooling, network" is the reason one outage stays local.
3. **Copy the app (B02), then copy the data (B03):** easy before hard. The sync vs async contrast is the core trade-off (safe or fast).
4. **Failover (B04):** a four-step loop (check, mark, reroute, promote) shows the automatic part as a process.
5. **Two styles (B05):** active-passive vs active-active, framed as cost vs speed.
6. **Two numbers (B06):** RTO and RPO turn the trade-offs into targets.
7. **The point (B07):** the real-world pattern, kept general, and the closing idea: everything important exists in more than one place.
8. **Your turn (B08):** the viewer applies sync/async plus RTO/RPO to a banking app.

**Kept from the brief, but only in narration and these notes:** the restaurant-chain analogy, where each kitchen is a zone and the photocopied recipe book is the replicated data. A text card can't show it well. It can become a visual in a later cut.
