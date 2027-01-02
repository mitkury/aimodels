# Tencent

Official sources:

- TokenHub model list:
  https://cloud.tencent.com/document/product/1823/130051
- TokenHub API guide:
  https://cloud.tencent.com/document/product/1823/130078
- TokenHub release history:
  https://cloud.tencent.com/document/product/1823/130675
- Hy Token Plan model descriptions:
  https://cloud.tencent.com/document/product/1823/130060
- Tencent company information: https://www.tencent.com/about.html

Use TokenHub's `model` values as the canonical IDs for Tencent-created models.
The model list establishes the 256K context, 128K maximum output, reasoning,
structured output, and function calling for Hy3 and Hy3 Preview.

TokenHub is also a provider for selected models from other creators. Record
those relationships in `data/providers/tencent-provider.json`; translate an ID
only when Tencent's model list shows a spelling different from the creator's
canonical API ID.

## September 9, 2026 audit

[TokenHub model list](https://cloud.tencent.com/document/product/1823/130051),
[Hy4 guide](https://cloud.tencent.com/document/product/1823/132252),
and [release history](https://cloud.tencent.com/document/product/1823/130675)
establish the `hy4-preview` selector, 1,024K context, 64K output, and
August 28 API release. The
[first-party checkpoint](https://huggingface.co/tencent/Hy4-preview)
documents Apache-2.0 weights and thinking controls.

TokenHub also lists GLM-5.3, GLM-5.3 Flash, and DeepSeek's vision experiment.
The [API guide](https://cloud.tencent.com/document/product/1823/130078)
uses `deepseek/deepseek-v4-flash-vision-exp` for the latter; retain the
namespace in a provider override, not in the canonical DeepSeek ID.

## November 4, 2026 audit

The [release history](https://cloud.tencent.com/document/product/1823/130675)
dates the `hy4` API release to November 4. The
[Hy4 guide](https://cloud.tencent.com/document/product/1823/132252)
establishes 1024K context, 64K output, thinking, tools, structured output and
image input. Image understanding is new to the stable model; keep the
preview's text-only capabilities. No public Hy4 weight license was verified.

[Hy3's card](https://huggingface.co/tencent/Hy3) declares Apache-2.0, while
[Hy3 Preview](https://huggingface.co/tencent/Hy3-preview) uses the Tencent Hy
Community License Agreement (`tencent-hy-community`); keep a preview override.

The [current model list](https://cloud.tencent.com/document/product/1823/130051)
also verifies K3.1 Pro, M3.1 Flash, GLM-5.3-FlashX, and the factory-hosted
`deepseek/deepseek-flash` route. The historical V4 Flash route is explicitly
`deepseek/deepseek-v4-flash`; map it with an override rather than emitting an
unlisted bare ID. V4 Pro still has a documented bare selector.
MiniMax selectors use lower-case IDs here.
Restrict Kimi and MiniMax mappings to their currently listed records. Retain
M2.7 until its November 17 retirement, but remove GLM-5V-Turbo, explicitly
shut down October 30. Provider-specific output limits remain in these source
notes; the schema cannot encode them as intrinsic model limits.

## November 17, 2026 audit

[Tencent's November 16 announcement](https://www.tencent.com/tencent-launches-hy4-flash-to-power-high-speed-cost-efficient-ai-deployment-for-everyday-workflows/)
and [TokenHub model list](https://cloud.tencent.com/document/product/1823/130051)
document `hy4-flash`, a 1M context, image input, thinking, tools, and
structured output. TokenHub labels the maximum output as 64K. Vercel's
published output limit is 64,000. The catalog leaves the exact output limit
unset. The model is also listed by
[OpenRouter](https://openrouter.ai/tencent/hy4-flash),
[Vercel AI Gateway](https://vercel.com/ai-gateway/models/hy4-flash),
and [ZenMux](https://zenmux.ai/tencent/hy4-flash).

[TokenHub's world-model guide](https://cloud.tencent.com/document/product/1823/136578)
documents `hy-world2-panorama` for text- and image-conditioned panorama
generation on its image task endpoint. [OpenRouter](https://openrouter.ai/tencent/hy-world-2.1-panorama)
uses `tencent/hy-world-2.1-panorama`. TokenHub also lists a separate 3D scene
model whose output is outside the catalog's current capabilities.

## November 19–20, 2026 weight releases

Tencent published [Hy4](https://huggingface.co/tencent/Hy4) and
[Hy4 Flash](https://huggingface.co/tencent/Hy4-flash) weights under the Tencent
Hy License, Version 1.0 (`tencent-hy-license`). Both cards link FP8 and
pretrained base checkpoints. The original TokenHub API release dates and IDs
are unchanged. The download links do not establish a Hugging Face Inference
Providers route.

[Together AI](https://www.together.ai/blog/tencent-hy4) launched Hy4 on
November 19 with the case-sensitive serving ID `tencent/Hy4`.

## November 24, 2026 Hy-MT3 release

Tencent's [Hy-MT3 model card](https://huggingface.co/tencent/Hy-MT3-30B-A3B)
dates the Apache-2.0 release of `tencent/Hy-MT3-1.8B`,
`tencent/Hy-MT3-7B`, and `tencent/Hy-MT3-30B-A3B` to November 24. They are
text-to-text translation checkpoints covering 102 languages. The card's
deployment section gives an 8,192-token maximum context and recommends, but
does not define as a hard ceiling, 4,096 generated tokens. Do not replace that
documented deployment limit with the larger positional value in `config.json`.
No first-party hosted API or Hugging Face Inference Providers route was
verified for these checkpoints.

## November 26, 2026 audit

[TokenHub release history](https://cloud.tencent.com/document/product/1823/130675)
dates the hosted translation upgrade to November 25. The
[model catalog](https://cloud.tencent.com/document/product/1823/130051)
lists `hy-mt3-pro`, `hy-mt3-plus`, and `hy-mt3-lite` and retains
their respective `hy-mt2-*` aliases. It advertises 8K context and 4K output.
The hosted tiers are separate catalog records because the docs do not tie
each tier to an exact public checkpoint.

The [Tencent WeMM-Ecom repo](https://github.com/Tencent/WeMM-Ecom) and
[35B-A3B card](https://huggingface.co/tencent/WeMM-Ecom-35B-A3B) link five
Apache-2.0 checkpoints. Each accepts text, images and video, returns text,
and supports hybrid thinking and a 262,144-token context. The
[November 24 public release commit](https://github.com/Tencent/WeMM-Ecom/commit/42f2a0e1d9a0a882897edc82ecc0719637aa3722)
follows the [November 23 weight upload](https://huggingface.co/tencent/WeMM-Ecom-35B-A3B/commit/8f4f44f36d8e34b56a48e0f6f7f101e9b5737e82).
TokenHub exposes no WeMM-Ecom checkpoint selectors. Exclude those IDs and the earlier Hy-MT3 checkpoint
IDs from its default coverage.

[Ollama's cloud model list](https://ollama.com/api/tags) reports the direct
API selector `hy4`. The [library page](https://ollama.com/library/hy4)
uses `hy4:cloud` for CLI use.

## December 9, 2026 audit

`tencent/hy4-preview` is absent from the [OpenRouter model list](https://openrouter.ai/api/v1/models?output_modalities=all)
and its [endpoint list](https://openrouter.ai/api/v1/models/tencent/hy4-preview/endpoints)
returns no active endpoints. Remove that route and keep the historical
`hy4-preview` record. OpenRouter continues to list `tencent/hy4`.

## December 10, 2026 audit

Tencent's [WeMM-Embedding-Omni release](https://github.com/Tencent/WeMM-Embedding#news)
lists five Apache-2.0 checkpoints. The December 9 weight uploads verify
[`0.9B`](https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B/commit/d0ecc516e5b0dadc2e25a9adb172c09926d66895),
[`3B`](https://huggingface.co/tencent/WeMM-Embedding-Omni-3B/commit/66c84be57c74d9664008ede936ba24bd60e98598),
[`5B`](https://huggingface.co/tencent/WeMM-Embedding-Omni-5B/commit/3cc55aca7b2b4e67c5f1bac157ad91c5da180564),
[`9B`](https://huggingface.co/tencent/WeMM-Embedding-Omni-9B/commit/b60b7e43daff2e91f710487a7d779e46b72926b0), and
[`35B-A3B`](https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B/commit/8ddb421f8f5af397c677cd34c1a5478a288d5aa5).
The cards document normalized embeddings from text, images, audio, and video,
at full dimensions of 1,024, 2,048, 2,560, 4,096, and 2,048 respectively.
No TokenHub selector or uniform token ceiling was verified.

## December 17, 2026 audit

The [Hy Image 3.5 announcement](https://hunyuan.tencent.com/research/hy-image35)
and [TokenHub API guide](https://indonesia.tencentcloud.com/ind/document/product/1300/83708)
verify `hy-image-v3.5`, with text and reference images as inputs and output up
to 2,048 by 2,048. Its multi-image mode documents a hard cap of 60 images per
task including auxiliary images, so the quantity of final images can be lower.

## December 24, 2026 audit

The [Hunyuan update log](https://hunyuan.tencent.com/model/hy-model/update-log)
and [Hy4.1 Flash tree](https://huggingface.co/tencent/Hy4.1-flash/tree/main)
document the December 24 release with text and image inputs, thinking and
tool calling. Tencent also published the
[INT4 checkpoint](https://huggingface.co/tencent/Hy4.1-flash-INT4/tree/main).
Both use the [Tencent Hy License](https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE).
[OpenRouter](https://openrouter.ai/tencent/hy4.1-flash) and
[Vercel AI Gateway](https://vercel.com/ai-gateway/models/tencent/hy4.1-flash)
use `tencent/hy4.1-flash`.

[DeepInfra’s model card](https://deepinfra.com/tencent/Hy4.1-flash) documents the direct API selector `tencent/Hy4.1-flash`.

## December 25, 2026 audit

The December 24 [TokenHub changelog](https://cloud.tencent.com.cn/document/product/1823/130675)
confirms an in-place upgrade from Hy4 Flash to Hy4.1 Flash under the same
selector. Map the new checkpoint to the existing `hy4-flash` ID on
TokenHub. [OpenRouter](https://openrouter.ai/tencent/) still lists
separate Hy4 Flash and Hy4.1 Flash models.

## December 26, 2026 audit

[OpenRouter's endpoint list](https://openrouter.ai/api/v1/models/tencent/hy4.1-flash:tee/endpoints)
lists an active Chutes route as `tencent/hy4.1-flash:tee`.
The [Chutes live catalog](https://llm.chutes.ai/v1/models) gives the direct
selector `tencent/Hy4.1-Flash-TEE` and identifies the underlying checkpoint
as `tencent/Hy4.1-flash-INT4`.

## December 31, 2026 audit

The December 29 [Joi C1-Avatar upload](https://huggingface.co/tencent/Joi-C1-Avatar/commit/4e1a70f4fa86aa01a5e1ebd9bd5e0543d9d1f22d)
publishes the Turbo backbone, lightweight decoder, and optional 720p
super-resolution weights. The [model card](https://huggingface.co/tencent/Joi-C1-Avatar)
documents portrait and speech inputs and the MiniMax H3 Community License
for the backbone, including territorial restrictions. The repository lists
the Standard edition and Joi-Refiner as future releases.

## January 2, 2027 audit

[Runware's model changelog](https://runware.ai/docs/changelog/models)
schedules removal of the 3D mesh-generation selector
`tencent:hunyuan-3d@3.1-pro` for January 3 at 16:00 UTC and names
`tencent:hunyuan-3d@3.6` as its replacement. The catalog currently has
no 3D mesh output capability for these routes.
