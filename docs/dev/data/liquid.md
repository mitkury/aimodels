# Liquid AI

- [LFM3 release](https://www.liquid.ai/blog/lfm3)
- [API model list](https://docs.liquid.ai/api/models)
- [Text generation API](https://docs.liquid.ai/api/guides/text-generation)
- [LFM3-1.7B weights and license](https://huggingface.co/LiquidAI/LFM3-1.7B)

LFM3-1.7B is the October 27, 2026 text release, with tools and structured
output. The Liquid API documents 128,000 context tokens. Self-hosted
weights support 262,144 tokens and use the LFM Open License v1.0.

## November 17, 2026 audit

[Liquid's November 16 release](https://www.liquid.ai/blog/d1-2) documents
`d1.2` and `d1.2-ultra` with text, image, and audio input and structured
decision responses. Call them on `/decisions/v1/systemone`. They use no
output tokens. The OpenAI-compatible Liquid endpoint remains mapped to
its text model. OpenRouter lists [d1.2](https://openrouter.ai/liquid/d1.2)
and [d1.2-ultra](https://openrouter.ai/liquid/d1.2-ultra) on its decisions
and extractions interfaces and advertises a 65,536-token context there.

## November 28, 2026 audit

Liquid's [November 27 launch](https://x.com/liquidai/status/2126374995399975380)
announces `d1.3-ultra` in the Liquid Console and describes ranked choices
and extraction from images and audio. The [native decisions API](https://docs.liquid.ai/api/guides/decisions)
uses `/decisions/v1/systemone`. The public model table still describes d1.2,
so the new model's context limit and pricing are unset. Liquid lists
OpenRouter and Vercel as forthcoming.

## December 1, 2026 audit

The [OpenRouter decisions list](https://openrouter.ai/api/v1/models?output_modalities=decisions)
and [live provider endpoint](https://openrouter.ai/api/v1/models/liquid/d1.3-ultra/endpoints)
verify `liquid/d1.3-ultra` with Liquid as the serving provider and a
65,536-token route limit. Keep the intrinsic native limit unset.

## December 16, 2026 audit

[OpenRouter's endpoint API](https://openrouter.ai/api/v1/models/liquid/d1.3/endpoints)
lists `liquid/d1.3` with an active Liquid endpoint. The Decisions listing
documents text and image input and a 65,536-token context. The response
contains probabilities with zero generated tokens. Native Liquid API
availability of this exact selector is unverified.
