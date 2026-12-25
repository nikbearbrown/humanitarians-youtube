# STEM Video: How Does Token Pricing Work in AI APIs? — Narration Draft

## B00A — Presenter intro
Hi, I'm Aishwarya from the Humanitarians AI team.
This video is about token pricing: what an AI API actually charges you for, why a reply costs more than a question, and how to estimate a bill before you get one.

## B00 — Cold open
Translate one sentence into different languages and send each version to the same AI model. You'd expect the same price. A 2023 study found the same text can take up to fifteen times as many tokens in one language as in another. AI APIs don't charge for words or characters. They charge for tokens.

## B01 — What a token is
Method: start with what the model actually reads. A token is a chunk of text: a whole word, part of a word, a space or a punctuation mark. Each model has a fixed vocabulary of these chunks, usually built by merging the character pairs that show up most often in its training text. Common English words become one token. Rare words split into several. OpenAI's rule of thumb: in English, a token is about four characters, or three quarters of a word.

## B02 — How models count them
Every request has two counts. Input tokens are everything you send: the system prompt, the conversation so far, and any files. Output tokens are everything the model writes back, and on models that reason before answering, that reasoning is billed as output too. The count depends on the model's tokenizer. Anthropic says its newer tokenizer can use up to thirty-five percent more tokens for the same text. So count with the model you'll actually use: providers offer tokenizer tools and counting endpoints for this.

## B03 — Why output costs more
Output almost always costs more than input. On Anthropic's current Claude models, an output token costs five times as much as an input token. Part of the reason is how the model runs. It reads your whole prompt in one parallel pass. But it writes its answer one token at a time, and each new token needs another full pass through the model. Providers don't publish their cost formulas, but that's why each output token takes more computing time than an input token.

## B04 — Estimating the cost
Here's an estimate. Say an input token costs one unit and an output token costs five, the ratio from before. A request with 2,000 input tokens and 500 output tokens costs 2,000 units for the input and 2,500 for the output. Output was a fifth of the tokens, but more than half the cost. To get a real bill, multiply by your provider's price per unit and by how many times the request runs. Two discounts help. Prompt caching bills a repeated prompt prefix at a fraction of the input price, and batch requests cost half if you can wait for the results.

## B05 — Handoff
Your turn. Take one prompt you use often and count its tokens with your model's tokenizer. Guess how long a typical reply is, then work out what a thousand runs would cost. Then check which part costs more: what you send, or what comes back.

## B06 — Outro
How Does Token Pricing Work in AI APIs? Built with Claude, for Humanitarians AI.
