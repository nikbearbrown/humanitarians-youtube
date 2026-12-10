# Explainer — Never More Than Twice

**Week:** 13
**Type:** STEM / AI explainer

- **Video:** not yet published
- **Drive:** [Medhavy_Kehinde / STEM Topic / never-more-than-twice](https://drive.google.com/drive/folders/1mWoL1LnLlGTkZ1crMTQ7V6ESD9Sdy9Vl?usp=drive_link)
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)

## What it covers

Ring all-reduce in my gradmesh repo, built from raw TCP sockets. Each worker sends 2D(N-1)/N bytes, which stays under twice the gradient however many workers join; passing every gradient around sends D(N-1). Measured at 2 to 8 workers, it matches the formula to within two bytes: 6 MB against 12 at four workers, 7 against 28 at eight. After 60 steps the four workers hold bit-for-bit identical parameters, and differ from one process training alone by at most 2.98e-08, from addition order.

## Why this topic, this week

Pairs with Chapters 29, 3 and 4, where facts lost their date and author when they were copied. All-reduce is a copy built so every worker ends with the same numbers, and the tests still check every value.

## Limits

- Loopback TCP on one machine. Traffic is counted; network time is not measured here.
- The video does not claim the ring is faster. In the repo's own scaling runs that depends on the compute per step.
