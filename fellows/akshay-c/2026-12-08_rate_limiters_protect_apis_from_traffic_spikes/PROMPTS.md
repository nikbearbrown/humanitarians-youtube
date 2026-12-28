# PROMPTS - How Rate Limiters Protect APIs from Traffic Spikes

## Project

Creator: Akshay Chavan  
Channel: @HumanitariansAI  
Format: Brutalist technical explainer  
Topic: API Rate Limiting & Traffic Shaping  
Landscape master: 3840x2160  
Portrait master: 2160x3840  
Frame rate: 24 fps  
Narration engine: Kokoro  
Voice: am_onyx  

## Creative direction

Create a high-contrast system-design explainer illustrating how rate limiters protect APIs from traffic spikes, boundary bursts, and cascading overload.

Maintain a dark Brutalist visual style with large typography, simple geometric boxes and cards, strong contrast, and restrained accent colors (`#111111` BG, `#F2EEE8` FG, `#C46F4B` ACCENT, `#78A083` GOOD, `#B65C5C` BAD, `#5C8BB6` BLUE, `#5D584F` BORDER).

Keep title, primary architecture diagram, annotations, and caption areas visually separated.

Do not allow arrows to pass through boxes, labels, titles, captions, or other arrows.

Keep all text well inside safe margins (Title safe insets: Landscape `[192, 3648]`, `[108, 2052]`; Portrait `[108, 2052]`, `[192, 3302]`).

Keep diagrams readable at 4K YouTube viewing sizes with explicit font sizes (`font="Georgia"`, minimum 26pt).

## Beat plan

B00 - Thundering herd traffic spike overwhelming unprotected API servers and exhausting database connections.  
B01 - Edge rate limiter gating incoming requests, forwarding allowed traffic and returning HTTP 429 for excess.  
B02 - Fixed window counter timeline showing boundary burst allowing 2x traffic across adjacent minute boundaries.  
B03 - Sliding window counter weighting previous and current window counts to enforce a strict rolling limit.  
B04 - Token bucket diagram showing steady refill rate, burst capacity, token consumption, and 429 when empty.  
B05 - Leaky bucket FIFO queue absorbing bursty input and emitting constant-rate smoothed outflow.  
B06 - Distributed rate limiting across multiple API gateway nodes sharing an atomic Redis Lua script.  
B07 - Production rate-limit response headers and client exponential backoff with jitter.  
B08 - Branded Humanitarians AI outro card.
