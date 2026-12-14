# PROMPTS — One Defect, Ninety-Five Times

The three composer beats, verbatim as they appear on screen.

## B00 — cold open

```
claude "turn last week's hand-found defect into something check can report"
```

Answered:
- 473 gate tests that cannot do their job
- in 95 of 97 recipes
- all four shapes came from one template

## B03 — the week's ask

```
claude "detect these four shapes by reading the text — execute nothing"
```

Answered:
- recognise the shape from the text
- never execute a recipe's test
- and never edit a recipe

## B10 — your turn (the scaffolded task)

```
claude "find every '|| true' and 'find -exec ... \;' here — then tell me if it is one defect or many"
```

With the discriminator on screen:
- **GOOD:** one template defect, one edit
- **BAD:** N tickets, N people, N months
- the count decides who has to care

## Why the task is shaped this way

The search half is trivial and will almost certainly hit — both shapes are
common, and this repository found 190 of one of them. The *counting* half is the
real exercise, and it is the episode's framework question: a finding that
appears in ninety-five places is usually one defect in something shared, and
filing it ninety-five times is how a fixable problem becomes a permanent one.

It is also the task that produced this episode's own closing finding: searching
for `|| true` while checking whether the new checker was wired into CI is what
turned up the same shape in the repository's own `package.json`.
