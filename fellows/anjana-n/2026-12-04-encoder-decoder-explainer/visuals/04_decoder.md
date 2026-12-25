# B04 — The Decoder

- The gold context vector feeds into the decoder (green blocks)
- The decoder generates one purple output token at a time
- Each generated token feeds back as input for the next step 
- First token generated from context alone; each subsequent one sees context plus all prior output
- Label: "autoregressive — built word by word, each choice shaping the next"
