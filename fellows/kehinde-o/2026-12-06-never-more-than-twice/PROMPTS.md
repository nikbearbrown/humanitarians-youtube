# PROMPTS — Never More Than Twice

## B00 — the cold-open ask
> I built ring all-reduce from raw TCP sockets. Show me why each worker's traffic stays
> under twice its gradient, however many workers join.

## B09 — the viewer handoff prompt
> A 100 MB gradient, 10 workers. How many megabytes does each worker send with ring
> all-reduce, and how many the obvious way?

(Ring: 2 x 100 x 9/10 = 180 MB. Naive: 100 x 9 = 900 MB.)
