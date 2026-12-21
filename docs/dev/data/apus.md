# APUS AI

[APUS's company profile](https://www.apusai.com/en/profile?tab=0) dates its
founding to 2014 and identifies Beijing as its headquarters.

## December 21, 2026 audit

The [December 21 weight commit](https://huggingface.co/apus-ailab/APUS-Reflex4-10M/commit/49f9f86b6a97698054a4f5a22fd7aad675ce93c2)
publishes all 33 Apache 2.0 shards of `apus-ailab/APUS-Reflex4-10M`. It bundles
Qwen4-35B-A3B with a separately trained decision head and memory selector.
The [deployment guide](https://huggingface.co/apus-ailab/APUS-Reflex4-10M/blob/main/docs/GUIDE.md)
documents text generation and a decision endpoint that accepts text, an
image, or six ordered frames. The native context ceiling is 1,048,576
tokens. The bundled runtime can use up to 10,485,760 tokens for long-text
memory and decision routes using NVMe offload. No hosted selector was verified.
