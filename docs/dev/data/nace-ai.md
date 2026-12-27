# Nace.AI

[Company overview](https://www.nace.ai/about) identifies Nace.AI as founded
in 2024 and headquartered in Palo Alto, California.

## December 15, 2026 audit

The [December 11 release](https://www.nace.ai/blog/drex-max-v2) and
[model reference](https://console.nace.ai/docs/drex/reference/models)
document `drex-max-v2` and `drex-latest` for `POST /v1/systemone`.
The native API returns probabilities for options and has a whole-request
limit of 262,144 tokens, including images, state, and questions.
[OpenRouter](https://openrouter.ai/api/v1/models/nace-ai/drex-max-v2/endpoints)
lists `nace-ai/drex-max-v2` with an active provider.

## December 27, 2026 audit

The [December 24 release](https://www.nace.ai/blog/drex-max-v2-5) and
[model reference](https://console.nace.ai/docs/drex/reference/models)
verify that `drex-max-v2.5` serves `drex-latest` and the legacy
`nacedm-latest` selector.
The pinned `drex-max-v2` still serves and handles the retired Finance
selector. V2.5 retains a 262,144-token whole-request budget for text,
images, questions and formatting, and returns structured decisions.
[Vercel's model list](https://ai-gateway.vercel.sh/v1/models) and
[v2.5 model card](https://vercel.com/ai-gateway/models/nace-ai/drex-max-v2.5)
verify `nace-ai/drex-max-v2.5` and `nace-ai/drex-max-v2`.
OpenRouter still lists the pinned v2 route.
