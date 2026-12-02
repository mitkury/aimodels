# T-Tech

Official sources:

- [T-Tech research](https://t-tech.dev/)
- [T-Technologies company information](https://t-technologies.ru/en/)
- [T-Decision-1 release](https://huggingface.co/blog/t-tech/t-decision-1)
- [T-Decision-1 checkpoint collection](https://huggingface.co/collections/t-tech/t-decision-1)

## December 2, 2026 audit

The December 1 release publishes five Apache 2.0 text decision checkpoints
under `t-tech/T-Decision-1-`, with suffixes `0.8B`, `2B`, `4B`, `9B`, and
`27B`. The public repositories include BF16 weights. The models return
probabilities over supplied choices or rubric values by scoring candidates
directly, with zero generated answer tokens. Their context limits are not
stated in the release. FP8 and GGUF are alternate weight formats of the same
models. No public hosted selector was verified.
