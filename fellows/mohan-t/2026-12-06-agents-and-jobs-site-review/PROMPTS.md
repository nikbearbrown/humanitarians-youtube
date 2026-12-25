# PROMPTS.md — Agents and Jobs – Website Review and Testing

All beats render from props in beat_sheet.json. No generated images, no paid API, no open slots.

## BHTF — Your Turn prompt

```
Here is my website: [URL]. Write me a test plan: which pages to crawl, how to check every link, which user flows to try by hand, and how to report what is broken.
```

Rubric:

- Does it separate broken links from sites that block bots?
- Does it test the phone layout?
- Does it check what a page claims against what it does?
