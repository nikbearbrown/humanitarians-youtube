# Week 18 Summary: How vLLM Works

- [16:9 video](https://drive.google.com/file/d/1y2E9azGRUOfSiDQ2BzsgqKhlvdU66WHB/view?usp=drive_link)
- [9:16 video](https://drive.google.com/file/d/1rvfmfPPewxrcSSTdbludQVmEFgIMrgvK/view?usp=drive_link)

We explored vLLM's production LLM serving architecture, covering PagedAttention, block tables, prefix caching, continuous batching, preemption, and key tuning flags.

## Key Takeaways

- Traditional KV caches pre-allocate contiguous GPU memory, wasting 60%–80% of VRAM.
- PagedAttention uses fixed-size blocks and per-request block tables, on-demand allocation, and custom CUDA kernels to reduce waste below 4%.
- Automatic Prefix Caching shares physical KV blocks across requests; Copy-on-Write allocates a new block only when a shared block is modified.
- Iteration-level continuous batching and chunked prefill replace idle static batches, while CUDA graphs reduce decode overhead.
- Burst traffic is handled by LIFO recomputation or swapping KV blocks to CPU RAM.
- Important `vllm.LLM(...)` settings include `block_size`, `enable_prefix_caching`, `enable_chunked_prefill`, `gpu_memory_utilization`, and `max_num_batched_tokens`.

## Sources

- Kwon et al., *Efficient Memory Management for Large Language Model Serving with PagedAttention* (SOSP 2023, arXiv:2309.06180)
- Official vLLM Engine and Feature Documentation
