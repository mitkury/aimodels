# MiniMax

Official sources:

- Current text models and callable IDs:
  https://platform.minimax.io/docs/guides/text-generation
- Model overview: https://platform.minimax.io/docs/guides/models-intro
- API overview: https://platform.minimax.io/docs/api-reference/api-overview
- Model release notes:
  https://platform.minimax.io/docs/release-notes/models
- MiniMax H3 video generation:
  https://platform.minimax.io/docs/guides/video-generation
- MiniMax M3 release: https://www.minimax.io/blog/minimax-m3
- Company information: https://www.minimax.io/about

The exact API IDs preserve MiniMax's capitalization. Highspeed variants are
separate selectable API IDs, so they remain catalog records even though MiniMax
documents them as having the same quality as their standard counterparts.

M3 and H3 now have published weights and custom licenses; see the dated audit
below. H3's API produces one 768p or 2K video per task; duration is 4–15
seconds, which the current catalog context schema cannot represent.

## September 9, 2026 audit

The [video-generation guide](https://platform.minimax.io/docs/guides/video-generation)
lists `MiniMax-H3-Max`, post-trained with fal.ai, for text/image-to-video
generation, at 480p or 768p and 5–15 seconds. Preserve the exact capitalization.
The catalog's existing video-output convention stores one result and supported
resolution labels; its schema cannot express the duration range. No initial
API release date was established.

## November 2, 2026 audit

The [text generation guide](https://platform.minimax.io/docs/guides/text-generation)
and [model card](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) establish
`MiniMax-M3.1-Flash`, 1,000,000 context, text/image/video input, text output,
reasoning and tools. The card declares `minimax-community`; do not inherit an
older MiniMax model's license. The [release notes](https://platform.minimax.io/docs/release-notes)
date the API release October 19. Maximum output remains unknown. OpenRouter's
verified paid route is `minimax/minimax-m3.1-flash`, not a native alias.

## November 4, 2026 audit

The first-party [M3 card](https://huggingface.co/MiniMaxAI/MiniMax-M3) supplies
`minimax-community`, while [H3](https://huggingface.co/MiniMaxAI/MiniMax-H3)
supplies `minimax-h3-community-license-agreement`. Replace their provisional
proprietary labels with those published identifiers. These licenses differ.

[M2.7's license](https://huggingface.co/MiniMaxAI/MiniMax-M2.7/blob/main/LICENSE)
is titled **NON-COMMERCIAL LICENSE** and requires separate written permission
for commercial use; record it as `minimax-m2.7-noncommercial`, not MIT.
[M2.5's own card](https://huggingface.co/MiniMaxAI/MiniMax-M2.5) identifies
`modified-mit`; both M2.5 variants override the M2.7 base license.

## November 12, 2026 audit

The [API release notes](https://platform.minimax.io/docs/release-notes/models)
date MiniMax H3 Image to November 10. The
[image generation guide](https://platform.minimax.io/docs/guides/image-generation)
documents both `MiniMax-H3-Image` and `MiniMax-H3-Image-Highspeed` with the
same text-to-image and editing inputs, up to ten images per request, and
custom sizes. The catalog lists the square sizes of the three output area
presets. The [H3 Image checkpoint](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image)
identifies its community license. A separate Highspeed weight license and
exact API launch date remain unverified.

## November 29, 2026 audit

The [November 26 H3 family announcement](https://www.minimax.io/blog/minimax-h3-family)
and [Video Generation V2 API reference](https://platform.minimax.io/docs/api-reference/video-generation-v2-create)
establish `MiniMax-H3-Highspeed`, `MiniMax-H3-Lite`, `MiniMax-H3-Max-Turbo`,
`MiniMax-H3-MG` and `MiniMax-H3-NC` as selectable IDs. The API documents
text, image, video and audio inputs for these variants and for the existing
`MiniMax-H3-Max`. Its current request ceilings take precedence over longer
clips discussed in the announcement. The [pricing table](https://platform.minimax.io/docs/pricing/overview#h3-series-extended-models)
uses the base `MiniMax-H3` ID with `480P` for H3 RH.

Cloudflare documents [Highspeed](https://developers.cloudflare.com/ai/models/minimax/h3-highspeed/)
as `minimax/h3-highspeed` and [Lite](https://developers.cloudflare.com/ai/models/minimax/h3-lite/)
as `minimax/h3-lite` through the Workers AI binding and AI Gateway.
The same catalog verifies [H3](https://developers.cloudflare.com/ai/models/minimax/h3/),
[H3 Max](https://developers.cloudflare.com/ai/models/minimax/h3-max/),
[H3 Image](https://developers.cloudflare.com/ai/models/minimax/h3-image/)
and [H3 Image Highspeed](https://developers.cloudflare.com/ai/models/minimax/h3-image-highspeed/)
as `minimax/h3`, `minimax/h3-max`, `minimax/h3-image` and
`minimax/h3-image-highspeed`.

## December 4, 2026 audit

The [M4 announcement](https://www.minimax.io/blog/m4) and
[Chat Completions reference](https://platform.minimax.io/docs/api-reference/text-openai-api)
document the public `MiniMax-M4` API selector, a 1,000,000-token context,
text/image/video input, adaptive reasoning, and tools.
[OpenRouter](https://openrouter.ai/api/v1/models/minimax/minimax-m4/endpoints)
and [Vercel AI Gateway](https://vercel.com/changelog/minimax-m4-now-available-on-ai-gateway)
serve it as `minimax/minimax-m4`. MiniMax's [release repository](https://github.com/MiniMax-AI/MiniMax-M4)
says the weights will follow. The catalog records the current hosted release.

## December 15, 2026 audit

MiniMax's [API reference](https://platform.minimax.io/docs/api-reference/text-openai-api)
and [pricing overview](https://platform.minimax.io/docs/pricing/overview)
list the pay-as-you-go `MiniMax-M4-Highspeed` selector with the same
1,000,000-token context and documented capabilities as `MiniMax-M4`.
The API reference separately lists `DeepSeek-Flash`, and the
[model catalog](https://platform.minimax.io/docs/guides/models-intro)
identifies the checkpoint as DeepSeek V4.1 Flash 1214.

## December 22, 2026 audit

[Fireworks' serverless tier table](https://docs.fireworks.ai/guides/spot-serverless)
documents `accounts/fireworks/models/minimax-m3p1-flash` and
`accounts/fireworks/routers/minimax-m3p1-flash-spot` as separate selectors.

## December 30, 2026 audit

[Runware's December 29 changelog](https://runware.ai/docs/changelog/models/2026)
adds [`minimax:m4@highspeed`](https://runware.ai/docs/models/minimax-m4-highspeed)
on its Chat Completions and Messages APIs. It documents the same million-token
context and text, image and video inputs as the existing
[`minimax:m4@0`](https://runware.ai/docs/models/minimax-m4) route. Forced
`tool_choice` is available on standard M4, while Highspeed chooses its own
tool calls.
