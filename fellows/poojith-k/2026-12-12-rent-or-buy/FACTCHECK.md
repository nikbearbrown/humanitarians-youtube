# Rent or buy: judging decisions without seeing the future — Claim ledger

| ID | Beat | Claim | Source and scope |
| --- | --- | --- | --- |
| T1 | B00INTRO | Skis in the example cost $10 per ski day to rent and $100 to buy. The number of ski days is unknown when each decision is made. | Invented prices from the Dec 12 brief. Manasse, “Problem Definition,” gives the model. CMU notes §26.2 sets out the discrete model, with purchasing available before skiing that day. |
| T2 | B01HINDSIGHT | For N ski days, renting costs $10N and buying costs $100. Hindsight cost is min($10N, $100). Rent for fewer than ten days, either is optimal at ten, and buy for more than ten. | CMU notes §26.2, hindsight benchmark, scaled by $10. The crossing and the tie follow directly. |
| T3 | B02RULE | Rent on ski days one through nine. Buy at the start of day ten if it occurs. The cumulative path is $10N through day nine and $190 from day ten onward. | CMU notes §26.2.1, definition of Alg_B, with B = 10 rental days. Manasse, “Key Results,” discussion of purchase on demand after prior rentals. |
| T4 | B03WORST | At ten days the rule pays $90 + $100 = $190 against $100 in hindsight. The ratio is 190/100 = 1.9 = 2 − 1/10. Every longer season ties that worst case. Shorter seasons have ratio 1. | CMU notes §26.2.1, Lemma 26.1 upper-bound cases. Arithmetic from the invented prices. |
| T5 | B04OPTIMAL | No deterministic policy in this model has a smaller worst-case ratio. | CMU notes §26.2.1, Lemma 26.1 lower bound. If a rule buys on day d, stop that day. For d < 10 the ratio is 1 + 9/d ≥ 2. For d > 10 it is (d + 9)/10 ≥ 2. Day 10 attains 1.9. Always renting has an unbounded ratio on arbitrarily long seasons. |
| T6 | B05TAKEAWAY | The competitive ratio here is the largest, across possible season lengths, of the rule's cost divided by the minimum cost for the same season with hindsight. | CMU notes §26.1 and Lemma 26.1. Karlin et al., Abstract, compares online caching cost with the least cost for the same input. Sleator and Tarjan, §4 “Paging,” compares online policies with the optimal offline rule. |
| T7 | B00INTRO, B99CREDIT | The episode opens with the standard intro and AI narration disclosure and ends with a silent three-line credit. | Dec 12 video brief and standing Videos rules. |

## Sources

- A. R. Karlin, M. S. Manasse, L. Rudolph and D. D. Sleator (1988). “Competitive snoopy caching.” *Algorithmica* 3, 79–119, Abstract. [Publisher DOI](https://doi.org/10.1007/BF01762111). The publisher gives 79 as the first page.
- M. S. Manasse (2008). “Ski Rental Problem.” *Encyclopedia of Algorithms*, pp. 849–851, “Problem Definition.” The author's proof of the revised entry shows the buy-on-demand model in “Key Results.” [2008 publisher DOI](https://doi.org/10.1007/978-0-387-30162-4_378) · [Author copy](https://www.researchgate.net/publication/249593527_Ski_Rental_Problem).
- D. D. Sleator and R. E. Tarjan (1985). “Amortized efficiency of list update and paging rules.” *Communications of the ACM* 28(2), 202–208, §4 “Paging.” [Publisher DOI](https://doi.org/10.1145/2786.2793).
- Carnegie Mellon University, “Online Algorithms,” §26.1 and §26.2.1, Lemma 26.1, pp. 277–278 for the ski-rental setup and result. [Course notes](https://www.cs.cmu.edu/~15850/notes/lec26.pdf#page=3).

## Omitted claim

PR #464, Nov 29 project SCRIPT.md B01SHIFT and FACTCHECK.md B01SHIFT, verifies the solver benchmark. Those public files do not establish that the solver is given the whole shift in advance. The narration omits that tie-in.
