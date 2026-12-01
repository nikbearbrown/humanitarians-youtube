Claude wrote a first Rust version of Anthropic's Messages API in about a week. Shipping it took months. Here is why.

This week's second reel walks through Anthropic Engineering's post "Migrating our Messages API to Rust" (November 25, 2026), using the post's own figures.

The problem: some things are slow to solve but quick to check, like a sudoku. Code migrations usually rely on tests for the checking. Here the tests weren't enough. The ported tests had more than 100 weakened checks, and the API has far too many feature combinations to test. Just 20 yes-or-no options make 2^20 = 1,048,576 combinations, which is about 12 days of tests at one second each, for a single model.

The approach:
- The live Python API became the checker. Real requests ran through both versions, with the model run once and its reply replayed to Rust, and every step was compared without reading anyone's text. At first only about a quarter of inputs matched.
- Each new kind of difference went to a Claude agent. The agent reproduced it in a sandbox and fixed the Rust, and engineers reviewed every fix. When an agent's fix was only a shortcut that made the outputs match, an engineer rejected it, and that became a rule for every agent.
- By August, 99.6% of inputs matched. In September, public traffic moved to Rust: about 70% less CPU per request, and first tokens about 20% sooner.

We reproduced one of the differences the post describes. Python's json.dumps writes an emoji as text codes, while Rust's serde_json writes it as is. For the same sentence, Python produced 38 bytes and Rust 30, differing from byte 25. Both read back as the same text, but the prompts differ.

Try it yourself: ask an assistant to write the same emoji as JSON in Python and in Rust, then run both and compare the bytes.

Read the post: https://www.anthropic.com/research/migrating-api-to-rust

Chapters
0:00 A week to write, months to ship
0:09 Tests weren't enough
0:21 Too many combinations
0:30 The old API as the checker
0:42 One bug, reproduced
0:54 Agents fix, people review
1:07 The result
1:20 Verdict
1:28 Your turn

Credits
Figures: Anthropic, "Migrating our Messages API to Rust" (Nov 25, 2026), used with credit.
Sudoku puzzle: Tim Stellmach, CC0, Wikimedia Commons — https://commons.wikimedia.org/wiki/File:Sudoku_Puzzle_by_L2G-20050714_standardized_layout.svg
Sudoku solution: Cburnett, CC BY-SA 3.0, Wikimedia Commons — https://commons.wikimedia.org/wiki/File:Sudoku_Puzzle_by_L2G-20050714_solution_standardized_layout.svg
Viking ship replica under construction, Roskilde: Bernard de Go Mars, CC BY-SA 4.0, Wikimedia Commons — https://commons.wikimedia.org/wiki/File:Construction_Drakkar,_Roskilde,_Denmark_(1)_03.jpg

Production note: narration is Kokoro TTS (am_onyx), local and free. Built with the brutalist.art toolkit (Remotion), with no paid services. The JSON comparison was run locally with Python 3.11 and serde_json 1.0.140.

TAGS: Anthropic, Claude, Rust, Python, API migration, Messages API, verification, shadow testing, AI agents, JSON, software testing, Humanitarians AI, Computational Skepticism

HASHTAGS: #Rust #Claude #HumanitariansAI
