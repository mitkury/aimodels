# River AI

The [company introduction](https://river.ai/introducing-river-ai) dates River
AI's public launch to 2026 and describes its model training API.

The [River-1 Base model card](https://huggingface.co/riverai-org/River-1-Base) describes
a pretrained text completion model with 1,048,576 context tokens.
The [checkpoint upload](https://huggingface.co/riverai-org/River-1-Base/commit/5cda25dec1406aad29c73dbe2c087a0ec05225ba)
publishes 254 weight shards. The current
[River Open Model License](https://huggingface.co/riverai-org/River-1-Base/blob/main/LICENSE)
was published in a [follow-up commit](https://huggingface.co/riverai-org/River-1-Base/commit/89ec1a28776df17cd27a4289a83b4ff00e93e298).
River's [platform documentation](https://docs.river.ai/) covers training and
deployment. The model card establishes the downloadable checkpoint.

## January 2, 2027 audit

River's [inference quickstart](https://docs.river.ai/guides/inference/) and
[current serving catalog](https://docs.river.ai/guides/inference-models/)
list `river/River-1-Base` on `POST /v1/completions`. The hosted limit is
131,072 output tokens within a 1,048,576-token window. The serving catalog
also supplies River's exact IDs for its currently hosted Kimi, DeepSeek,
Nemotron, Qwen and GLM models. OpenRouter's [live endpoint list](https://openrouter.ai/api/v1/models/river/river-1-base/endpoints)
confirms an active River endpoint for `river/river-1-base`.
