# Rent or buy: judging decisions without seeing the future

## B00INTRO — The ski rental problem

Hi, I am Poojith and this video is about judging decisions without seeing the future. This video uses AI-generated narration. Imagine skis rent for ten dollars a day or cost one hundred dollars to buy. You have to decide day by day, without knowing how many days you'll ski.

## B01HINDSIGHT — The cheapest choice in hindsight

On this chart, the bottom axis is days skied and the side axis is total cost. Renting adds ten dollars each day. Buying stays at one hundred. If you knew the season would last fewer than ten days, you'd rent. For ten or more days, buying is at least as cheap. On day ten, both choices tie.

## B02RULE — Rent nine days, buy on day ten

Without that preview, try the break-even rule. Rent for the first nine days you ski. If you're still skiing on day ten, buy before you ski that day. Your cost follows the rent line up to ninety dollars, then jumps to one hundred and ninety and stays there.

## B03WORST — The worst case

Suppose day ten is your last day. You spent one hundred and ninety dollars, and buying from the start would have cost one hundred. The ratio is one point nine, or two minus one tenth. That's a worst case. Shorter seasons match the hindsight cost, and longer seasons leave both bills where they are.

## B04OPTIMAL — Why another fixed rule cannot beat it

Buy earlier and stop on purchase day, and the ratio is at least two because renting would still be cheaper. Buy later and stop on purchase day, and those extra rentals also push the ratio to at least two. Rent forever, and the ratio keeps growing. No deterministic rule beats this worst-case guarantee.

## B05TAKEAWAY — The competitive ratio

That's the competitive ratio. For each possible season length, divide your rule's cost by the cheapest cost with hindsight, then take the largest ratio. That's how you judge a rule across futures you can't see. Thanks for watching.

## B99CREDIT — Silent credit

```text
Poojith K.
Humanitarians AI
@HumanitariansAI
```

## Visual direction

Use one evolving chart. The horizontal axis is days skied and the vertical axis is total cost. Label rent at $10 per day, buy at $100 and the break-even path directly. Highlight the tie at day ten, then reveal the break-even path through day nine and the jump from $90 to $190 on day ten. Show $190 ÷ $100 = 1.9. Lay out the same chart independently for portrait with labels large enough for phone viewing.
