Netflix staff used to search with filter forms. Now they can just ask. Here is how an AI turns a plain question into a search filter, and how Netflix checks its work.

This week's second reel walks through the Netflix Technology Blog post "The AI Evolution of Graph Search at Netflix: From Structured Queries to Natural Language" by Alex Hutter and Bartosz Balukiewicz (January 26, 2026). It uses the post's own diagrams.

The problem: people inside Netflix use hundreds of internal tools, each with its own filter forms. What they want is to type a question, like "movies from the 90s about robots, from the US."

The approach:
1. Under every form is one filter language. Netflix's example filter is a set of conditions joined by AND: genre is action, the country is the US, the year is between 1990 and 1999, and the title contains "robot".
2. The AI can't be shown everything, because some indexes have hundreds of fields and thousands of allowed values. So Netflix first finds the few fields and values that match the question and gives the AI only those.
3. Plain code checks every filter: does it parse, and are its fields and values real? If not, the filter can go back to the AI for another try.
4. Passing the check isn't the same as being right, so Netflix shows each filter as "chips" that a person can read and fix.

We tested one claim on a laptop. The post says that without the allowed values, the AI "would frequently hallucinate values that did not exist." We built a toy movie index (not Netflix's data) and had a small local model, Qwen3.5 4B, write filters for 20 questions. When it was shown only the field names, 3 of 20 filters passed our check, because it guessed codes like "GBR" and "KOR". One retry with the checker's error still left 3. When it was shown the real values, all 20 passed. One of those passing filters quietly dropped the robots from the robot question, and that is exactly why the chips matter.

Try it yourself: give an assistant a short list of allowed values and a question, ask for a filter, then check every value it used against the list.

Read the post: https://netflixtechblog.com/the-ai-evolution-of-graph-search-at-netflix-d416ec5b1151

Chapters
0:00 From filter forms to just asking
0:09 The problem: hundreds of tools
0:22 One filter language
0:35 Show the AI only what matters
0:49 Our test: why the values matter
1:03 Check it, show it
1:16 Verdict
1:26 Your turn

Credits
Diagrams: Netflix Technology Blog, "The AI Evolution of Graph Search at Netflix" (Alex Hutter, Bartosz Balukiewicz, Jan 26, 2026), used with credit.
Our test: a toy index, a local Qwen3.5 4B model run with llama.cpp at temperature 0, and our own filter checker.

Production note: narration is Kokoro TTS (am_onyx), local and free. Built with the brutalist.art toolkit (Remotion), with no paid services.

TAGS: Netflix, natural language search, text to query, LLM, RAG, retrieval augmented generation, hallucination, controlled vocabulary, search filters, Graph Search, local LLM, Humanitarians AI, Computational Skepticism

HASHTAGS: #AI #LLM #HumanitariansAI
