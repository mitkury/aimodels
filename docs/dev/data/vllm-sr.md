# Semantic Router Labs

## December 25, 2026 audit

The [model card](https://huggingface.co/vllm-sr/mobius-1) and [weight tree](https://huggingface.co/vllm-sr/mobius-1/tree/main)
verify an Apache 2.0 decision model with 65,536 positions. The lab also
publishes [FP8](https://huggingface.co/vllm-sr/mobius-1-fp8) and [INT4](https://huggingface.co/vllm-sr/mobius-1-int4)
formats. [System One's API documentation](https://app.vllm-sr.ai/docs) and
[live model list](https://app.vllm-sr.ai/v1/systemone/models) verify
`vllm-sr/mobius-1` for text, images, PDF and video input and typed
decisions. Its December 24 changelog says that legacy selectors such as
`vllm-sr/d3-ultra` and `vllm-sr/vela3-turbo` now resolve to MOBIUS-1.
The [vLLM blog](https://vllm.ai/blog/2026-12-02-v0.5-vllm-sr-ariadne-release)
dates the lab's launch to November 26, 2026. The lab's
[public profile](https://x.com/SemanticRouter) lists the United States.

## December 29, 2026 audit

The [Flash checkpoint upload](https://huggingface.co/vllm-sr/mobius-1-flash/commit/4b60ab29d4ad62381f4af3deffca7c731031cc88)
and [model card](https://huggingface.co/vllm-sr/mobius-1-flash) verify the
Apache-2.0 BF16 weights, with [FP8](https://huggingface.co/vllm-sr/mobius-1-flash-FP8)
and [INT4](https://huggingface.co/vllm-sr/mobius-1-flash-INT4) builds.
[System Duo's model reference](https://app.vllm-sr.ai/docs/models) and
[System One model list](https://app.vllm-sr.ai/v1/systemone/models) document
`vllm-sr/mobius-1-flash` for decisions over text, images, video, and PDF.
The [served request limit](https://app.vllm-sr.ai/docs/limits) is 65,536 tokens
and up to 4,096 questions. The API terms limit hosted use to research and
evaluation.
