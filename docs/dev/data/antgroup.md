# Ant Group

- [Model overview](https://developer.ant-ling.com/en/docs/models/ling)
- [API reference](https://developer.ant-ling.com/en/docs/api-reference/chat/openai)
- [Platform changelog](https://developer.ant-ling.com/en/docs/getting-started/changelog)
- [Company registration year](https://data.alibabagroup.com/ir_filings/SEC/BABA/000119312526231755/baba-20260331.htm)

The changelog dates Ling 3.2 Flash to November 5, 2026. Its API supports text,
images, video, reasoning, and tools. No public weights or model license
were verified for this release.

[3.1 Flash](https://huggingface.co/inclusionAI/Ling-3.1-flash) and its
[1019 checkpoint](https://huggingface.co/inclusionAI/Ling-3.1-flash-1019),
[3.0 Flash VL](https://huggingface.co/inclusionAI/Ling-3.0-flash-VL),
and [3.0 Tiny](https://huggingface.co/inclusionAI/Ling-3.0-tiny)
have MIT weights. Keep the native callable selectors. Tiny records 131,072
tokens from its [native configuration](https://huggingface.co/inclusionAI/Ling-3.0-tiny/blob/main/config.json).
Its card describes 256K with YaRN, and OpenRouter advertises that longer limit.

## November 17, 2026 audit

[OpenRouter](https://openrouter.ai/inclusionai/ling-3.2-flash%3Afree)
serves Ling 3.2 Flash as `inclusionai/ling-3.2-flash:free`. Ant's native
model selector remains `Ling-3.2-flash`.

## November 26, 2026 audit

The [Ling 3.2 Air card](https://huggingface.co/inclusionAI/Ling-3.2-air)
publishes MIT weights and documents text, image and video input, reasoning,
and function calling in local deployments. The 262,144-token setting is in the
serving recipe. The native model limit and a hosted selector remain unverified.

## November 27, 2026 audit

The [Air VL card](https://huggingface.co/inclusionAI/LingSante-3.1-air-VL)
and [Flash card](https://huggingface.co/inclusionAI/LingSante-3.1-flash)
publish MIT weights and document reasoning and native tool calling. Air VL's
[native configuration](https://huggingface.co/inclusionAI/LingSante-3.1-air-VL/blob/main/config.json)
sets 131,072 tokens. The card documents a 262,144-token serving configuration
with YaRN. Flash's card documents a 1-million-token window and its
[shipped configuration](https://huggingface.co/inclusionAI/LingSante-3.1-flash/blob/main/config.json)
sets 262,144 positions. Air VL's hosted routes
are [OpenRouter](https://openrouter.ai/inclusionai/lingsante-3.1-air-vl) as
`inclusionai/lingsante-3.1-air-vl` and
[DeepInfra](https://deepinfra.com/inclusionAI/LingSante-3.1-air-VL/api) as
`inclusionAI/LingSante-3.1-air-VL`. Both document structured output. The Flash
card links a Computrix listing, which did not expose a request selector in
the sources checked.

The [Ant Digital DTMaaS model catalog](https://maas.antdigital.com/models)
lists `lingdt-decision-fast-1.0`. [OpenRouter's decision model list](https://openrouter.ai/api/v1/models?output_modalities=decisions)
lists `antdigital/lingdt-decision-fast-1.0:free`, with 32,768 tokens for that
route. Native context remains unset because the
[integration guide](https://maas.antdigital.com/docs/lingdt-decision-api-guide)
did not expose readable request details during the audit.

[LingSante MedGuard's upstream API examples](https://github.com/inclusionAI/LingSante-MedGuard#single-api-call)
establish the same `lingsante-medguard-4b` selector on Ant Digital DTMaaS
and Computrix and document the regional base URLs. The DTMaaS catalog
lists a 64K context. The upstream repository publishes evaluation assets.

The [Ming Image 0.2 Design card](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design)
and [November 25 weight upload](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design/commit/675d9c3c3143ebece150b0b04b08f5edf0af80e4)
establish an MIT-licensed text-to-image model with 1024- and 2048-level
resolution presets.

## November 30, 2026 audit

The [ZwZ2 project](https://github.com/inclusionAI/Zooming-without-Zooming-v2)
and [November 30 checkpoint upload](https://huggingface.co/inclusionAI/ZwZ2-27B-Qwen3.8/commit/b008d5599c486312e7a92be04536f0d5b9644dd1)
establish `inclusionAI/ZwZ2-27B-Qwen3.8`, a Qwen3.8-based visual question
answering checkpoint. Its [configuration](https://huggingface.co/inclusionAI/ZwZ2-27B-Qwen3.8/blob/main/config.json)
sets 262,144 text positions. The main checkpoint does not declare a license.
The separate [GGUF distribution](https://huggingface.co/inclusionAI/ZwZ2-27B-Qwen3.8-GGUF)
lists Apache 2.0. No hosted route was verified.

## December 1, 2026 audit

The [Sing VL S1 27B card](https://huggingface.co/inclusionAI/SingVL_S1_27B)
and [weight upload](https://huggingface.co/inclusionAI/SingVL_S1_27B/commit/d8282123fdb9a345767477a676bd1e53faded594)
publish Apache 2.0 weights for text and image decisions. The model scores
candidate answers directly without generating output tokens. Its
[configuration](https://huggingface.co/inclusionAI/SingVL_S1_27B/blob/main/config.json)
sets 262,144 text positions. No hosted selector was verified.

## December 2, 2026 audit

The [Skill-Venus Embedding 0.6B card](https://huggingface.co/inclusionAI/Skill-Venus-Embedding-0.6B)
and [November 26 weight upload](https://huggingface.co/inclusionAI/Skill-Venus-Embedding-0.6B/commit/87aeaf66abac7058eb070da090421ba61bc6717a)
establish Apache 2.0 weights. The documented retrieval procedure normalizes
its 1,024-dimensional vectors, and the [retrieval configuration](https://huggingface.co/inclusionAI/Skill-Venus-Embedding-0.6B/blob/main/retrieval_config.json)
uses an 8,192-token input limit. No hosted selector was verified.

## December 7, 2026 audit

The [LemonDecider 4B Preview model card](https://huggingface.co/inclusionAI/LemonDecider-4B-preview)
documents a public BF16 checkpoint under `inclusionAI/LemonDecider-4B-preview`.
The [upstream history](https://huggingface.co/inclusionAI/LemonDecider-4B-preview/commits/main)
records the December 3 initial upload and the December 5 and 7 package updates.
The current Apache-2.0 checkpoint accepts up to 262,144 input tokens per
question and returns decision scores or probabilities without generating text.
The card documents a local runtime and does not establish an Ant Ling route.

## December 8, 2026 audit

The [December 7 weight upload](https://huggingface.co/inclusionAI/Ling-3.2-flash/commit/98c961533524ae1221a825e739409c1e1f7400b5)
and [model card](https://huggingface.co/inclusionAI/Ling-3.2-flash) verify
MIT weights for the existing `Ling-3.2-flash` identity. Add the checkpoint
ID as an alias and keep the earlier native API release date. [DeepInfra](https://deepinfra.com/inclusionAI/Ling-3.2-flash)
documents `inclusionAI/Ling-3.2-flash` with a provider-specific 262,144-token
limit. The [OpenRouter paid route](https://openrouter.ai/api/v1/models/inclusionai/ling-3.2-flash/endpoints)
is active again through DeepInfra. The free route has no active endpoint.

## December 25, 2026 audit

The [Ling 3.3 Flash model card](https://huggingface.co/inclusionAI/Ling-3.3-flash),
[weight history](https://huggingface.co/inclusionAI/Ling-3.3-flash/commits/main),
and [configuration](https://huggingface.co/inclusionAI/Ling-3.3-flash/blob/main/config.json)
verify MIT weights, text, image and video input, and 1,048,576 tokens. The
December 25 serving guide documents reasoning and tool-call parsers. No
direct Ant Ling API selector was verified. The separate DSpark checkpoint
requires this target model.

## December 26, 2026 audit

Ant's [pricing](https://developer.ant-ling.com/en/docs/models/price/) and
[Claude Code guide](https://developer.ant-ling.com/en/docs/integrations/claude-code/)
document the exact native selector `Ling-3.3-flash`.
[DeepInfra](https://deepinfra.com/inclusionAI/Ling-3.3-flash) serves it as
`inclusionAI/Ling-3.3-flash` with a provider-specific 262,144-token context.

The [Ant API overview](https://developer.ant-ling.com/en/docs/api-reference)
also documents `Ling-3.2-air`. The
[OpenRouter live endpoint](https://openrouter.ai/api/v1/models/inclusionai/ling-3.2-air/endpoints)
and the [ZenMux model list](https://zenmux.ai/api/v1/models) both confirm
`inclusionai/ling-3.2-air`. Ant's December pricing page names Flash 3.3 on both
aggregators, but their live listings do not yet expose that selector.

The [Agent-Venus upstream release](https://github.com/inclusionAI/Agent-Venus)
links downloadable BF16 [35B A3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
and [125B A6B](https://huggingface.co/inclusionAI/Agent-Venus-125BA6B) weights.
Their cards document text and image input, reasoning and tool parsers, and a
262,144-token serving configuration. The smaller checkpoint uses Apache-2.0
and the larger uses the Qwen Community License. A hosted Ant API selector
for either checkpoint remains unverified.

## December 27, 2026 audit

The [Uni-Merge project](https://www.inclusion-ai.org/Uni-merge/) and the
December 24 Apache-2.0 weight uploads for
[0.8B DomainMix](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1/commit/84cb468ffbc4b56b883f104847d26b6cfde0b67f)
and [0.8B General](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1/commit/7808daeecea84b29954022cecc53350d0453b38b)
document standalone text and image reasoning models. On December 27 the
creator added Q8_0, Q4_K_M and F16 vision projector files to those
[DomainMix](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1/tree/main/gguf)
and [General](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1/tree/main/gguf)
repositories and to the
[4B DomainMix checkpoint](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1/commit/67684961d2ed3e977af9ec9b3ff0a914e90ccb3d).
Their configurations specify 262,144 positions. Verified availability is
for local use.

## December 29, 2026 audit

The [Duo inference repository](https://github.com/inclusionAI/Duo) and
[Causal Base bundle](https://huggingface.co/inclusionAI/Duo-1.2-causal-base)
document full-duplex audio and video inputs and outputs.
The [four-step Distill](https://huggingface.co/inclusionAI/Duo-1.2-distill)
and [FP8 Distill](https://huggingface.co/inclusionAI/Duo-1.2-distill-quant)
weights are overlays that load alongside Causal Base. All use the
[MiniMax H3 Community License](https://huggingface.co/inclusionAI/Duo-1.2-causal-base/blob/main/LICENSE),
which limits the territories where it grants rights.

Ant Digital's [DT-OCR release](https://github.com/ant-research/DT-OCR)
and [December 28 weight upload](https://huggingface.co/inclusionAI/DT-OCR-1.0/commit/cee6d9c16fba1ee81d8701832f0c7605fcf469ef)
verify the Apache-2.0 model `inclusionAI/DT-OCR-1.0`. It reads document
images and produces text, OTSL tables, or LaTeX formulas. Its text
configuration has 262,144 positions. The 16,384-token generation setting
in the example is a request budget.

## December 30, 2026 audit

The [LLaDA 3.0 Live model card](https://huggingface.co/inclusionAI/LLaDA3.0-Live)
and [checkpoint upload](https://huggingface.co/inclusionAI/LLaDA3.0-Live/commit/3d3a73a77a570d88d3948000ee6bae9fc1849645)
establish the downloadable Apache 2.0 speech model. The repository ships
Thinker and Talker weights and their token router. It documents full-duplex
English and Chinese audio, generated text and speech, and local agent
delegation. The catalog leaves audio limits and hosted serving unspecified.

## December 31, 2026 audit

The December 30 [LLaDA 3.0 Air Preview upload](https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview/commit/04c7c7c0e05ca6d352e6e69b7ec72f3a5acca951)
contains the downloadable MIT checkpoint. Its [model card](https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview)
documents text and image inputs, reasoning, tool use and a native 262,144-token
window. The one-million-token serving option uses YaRN.

The [GroovaMusic release](https://huggingface.co/inclusionAI/GroovaMusic/commit/e8be8feaf4056f5411bed72fd510f0a5ba0390f0)
contains Producer and waveform decoder weights. The
[model card](https://huggingface.co/inclusionAI/GroovaMusic) documents
style and lyric conditioning and 48 kHz stereo generation under a
noncommercial academic research license.
