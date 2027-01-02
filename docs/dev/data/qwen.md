# Qwen

Qwen models are developed by Alibaba and exposed through Alibaba Cloud Model
Studio.

Official sources:

- Model Studio model catalog: https://help.aliyun.com/en/model-studio/models
- Qwen release posts: https://qwenlm.github.io/blog/
- Qwen model repositories: https://github.com/QwenLM
- Qwen3.8 open-weight model card:
  https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B
- Qwen3.8 release: https://qwen.ai/blog?id=qwen3.8
- Model Studio Token Plan model support:
  https://www.alibabacloud.com/help/en/model-studio/token-plan-harness-tool

The Model Studio catalog is region-aware and can include third-party models.
Use its exact Qwen IDs only for Alibaba provider mappings. Use Qwen's release
posts and model cards for creator-owned names, dates, and capabilities.

`Qwen/Qwen3.8-2.4T-A95B` is the canonical open-weight repository ID. Its custom
license is named `qwen3.8-max`, and its native context is 262,144 tokens even
though serving frameworks can extend it. Model Studio separately exposes the
proprietary `qwen3.8-max-preview`. Hosted selectors and downloadable checkpoints
remain separate records; consult the dated audit below for current mappings.

## September 9, 2026 audit

[Model Studio text models](https://www.alibabacloud.com/help/en/model-studio/text-generation-model)
and the [Max](https://www.qwencloud.com/models/qwen3.8-max) and
[Flash](https://www.qwencloud.com/models/qwen3.8-flash) pages establish hosted
`qwen3.8-max`, `qwen3.8-max-0902`, and `qwen3.8-flash`, with
one-million-token context, visual input, thinking, tools, and structured
output. Rounded output-limit labels are not converted into guessed exact
token counts. The dated selector is retained separately because equivalence
with the rolling selector is not explicitly established.

First-party model cards for [27B](https://huggingface.co/Qwen/Qwen3.8-27B)
and [Flash Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) establish
262,144-token native context and text/image/video understanding. Their
licenses differ: Apache-2.0 and Qwen Community 1.0 respectively. Do not copy
the hosted Flash context, license, or dedicated tool/JSON guarantees onto
downloadable checkpoints. All three checkpoint repository IDs are explicitly
excluded from the Qwen-native provider. Unverified API release dates are
omitted; a repository timestamp or ID suffix is not release evidence.

## November 2, 2026 audit

[Qwen3.8 Omni Flash](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-omni-flash)
documents text/image/audio/video input, text output, thinking, tools, a 1M
window and 131,072 output tokens. It is not a speech-output model.
[Qwen Audio 3.1 Realtime Plus](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-realtime-plus)
supports text/audio input and output and function calling, with 262,144 context
and 16,384 output tokens. Page update dates are not API launch dates. Only
Omni Flash has a verified OpenRouter route in this update; image 2.1 and other
realtime variants remain deferred until their exact IDs and limits are verified.

## November 9, 2026 audit

The [Qwen3.6 35B A3B model card](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)
documents Apache-2.0 weights, image and video understanding, reasoning,
tool calling, and 262,144 native context tokens. The model can be served
with a longer configured context. Use the native limit and the separately
verified OpenRouter route.

## November 12, 2026 audit

Alibaba's [Qwen4-Max-Preview guide](https://help.aliyun.com/en/model-studio/qwen4-max-preview)
lists the November 11 launch, 1M context, and 393,216 output tokens shared by
thinking and the final answer. It documents image and video input, tools,
and JSON Schema output. Access requires the Beijing
[Token Plan endpoint](https://help.aliyun.com/en/model-studio/base-url) and
its dedicated key. The preview runs through November 25 China time.

## November 17, 2026 audit

Alibaba's [launch announcement](https://www.alibabacloud.com/en/press-room/alibaba-unveils-qwen4-max?_p_lc=1)
dates the production release to November 16. The
[Model Studio guide](https://help.aliyun.com/zh/model-studio/qwen4-max)
documents the Beijing selector `qwen4-max`, text, image, and video input,
thinking, tool calls, structured output, and a 1,000,000-token context.
Maximum output is 262,144 tokens in thinking mode and 131,072 without
thinking. The earlier preview keeps its separate Token Plan route.
[OpenRouter](https://openrouter.ai/qwen/qwen4-max) and
[Vercel AI Gateway](https://vercel.com/ai-gateway/models/providers/alibaba)
list different namespaces for the production model.

[Together AI](https://www.together.ai/models/qwen4-max) also lists the
production model on its serverless API as `Qwen/Qwen4-Max`.

## November 23, 2026 audit

Qwen's official
[CustomVoice model card](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)
identifies the Apache-2.0 checkpoint
`Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice`. It accepts text and generates speech
with nine preset voices, instruction-controlled delivery, streaming, and ten
supported languages. The card does not establish a fixed output-duration
limit, so the catalog leaves the audio limit unknown.

[Together AI's November 20 launch](https://www.together.ai/blog/qwen3-tts)
serves that nine-voice CustomVoice model through its speech API as
`Qwen/Qwen3-TTS-12Hz-1.7B`. Its dedicated
[model page](https://www.together.ai/models/qwen3-tts-12hz-1-7b) confirms the
same selector and serverless availability. OpenRouter documents the same nine
voices under `qwen/qwen3-tts-1.7b`. These serving IDs are mapped to the exact
creator checkpoint rather than registered as separate intrinsic models. The
checkpoint is not a Model Studio selector and remains excluded from Qwen-native
availability.

## November 24, 2026 audit

Alibaba Cloud's [release log](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
dates `qwen-audio-3.1-live` and `qwen-audio-3.1-captioner` to November 23. The
[Live model page](https://help.aliyun.com/en/model-studio/qwen-audio-3-1-live)
documents full-duplex text/audio input and output plus function calling in the
Beijing and Singapore regions. Its 65,536-token limit applies only to system
instructions and function configuration text, so it is not recorded as the
model's total context window.

The [audio-tagging guide](https://help.aliyun.com/en/model-studio/audio-tagging)
and [HTTP API](https://help.aliyun.com/en/model-studio/qwen-audio-asr-captioner-http-api)
document the Beijing-only Captioner selector. It accepts one audio or video
file up to five minutes and returns time-aligned speech, sound, background, and
scene annotations. File duration is documented here rather than converted to
an unspecified catalog audio-context unit. Both hosted selectors are included
by the Qwen-native provider rule.

## November 25, 2026 Qwen4 Max Preview retirement

Alibaba's [Token Plan updates](https://www.alibabacloud.com/help/en/model-studio/token-plan-product-updates)
state that `qwen4-max-preview` retired at 10:00 UTC+8 on November 25. The old
selector remains callable but now automatically routes to `qwen4-max`, with
production pricing and usage accounting. Keep the preview's historical model
record, but map current Token Plan availability to `qwen4-max` rather than
claiming that the preview model is still served.

## November 30, 2026 audit

The [Qwen-Audio-Jev project](https://github.com/QwenAudio/Qwen-Audio-Jev)
links the [Base](https://huggingface.co/goodwin71/Qwen-Audio-Jev-Base)
and [Tiny](https://huggingface.co/goodwin71/Qwen-Audio-Jev-Tiny) checkpoints.
The November 29 [Base upload](https://huggingface.co/goodwin71/Qwen-Audio-Jev-Base/commit/f045f85430c4e7b3b9127edb508a88df688ad5ef)
and [Tiny upload](https://huggingface.co/goodwin71/Qwen-Audio-Jev-Tiny/commit/9096d6ddaf8f1bd6fa71500e0d5f54b96d5968a3)
publish CC BY-NC-SA 4.0 weights. The inference repository uses MIT for code.
Both models take text questions and audio and return decisions with no
generated text tokens. Tiny supports streaming decisions. Model Studio's
public catalog does not list either checkpoint as a callable selector.

## December 3, 2026 audit

Model Studio documents two selectable text-to-speech models,
[`qwen-audio-3.1-tts-plus`](https://help.aliyun.com/en/model-studio/qwen-audio-3-1-tts-plus)
and [`qwen-audio-3.1-tts-flash`](https://help.aliyun.com/en/model-studio/qwen-audio-3-1-tts-flash).
The [speech guide](https://www.alibabacloud.com/help/en/model-studio/realtime-tts-user-guide)
uses region-specific workspace endpoints. The native model cards do not
publish common context limits. Alibaba's [release notes](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
date the native Plus and Flash releases to October 21 and October 12,
respectively. OpenRouter's
[speech list](https://openrouter.ai/api/v1/models?output_modalities=speech)
added both under the `qwen/` namespace on December 2.

## December 4, 2026 audit

[Qwen4 upstream](https://github.com/QwenLM/Qwen4) dates the public weight
release to December 4. The [Apache 2.0 checkpoint](https://huggingface.co/Qwen/Qwen4-35B-A3B)
uses `Qwen/Qwen4-35B-A3B` for downloads. [Model Studio](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/qwen4-35b-a3b)
and [QwenCloud](https://docs.qwencloud.com/models/qwen4-35b-a3b) accept the
native selector `qwen4-35b-a3b`. The API documents text/image/video input,
tools, structured output, reasoning, 1,000,000 context tokens and up to
256K output in thinking mode. The weight configuration uses 1,048,576
positions. [Ollama](https://ollama.com/library/qwen4:35b-a3b) publishes the
local selector `qwen4:35b-a3b`.

## December 5, 2026 audit

[OpenRouter's endpoints](https://openrouter.ai/api/v1/models/qwen/qwen4-35b-a3b/endpoints)
verify `qwen/qwen4-35b-a3b` with active providers. The
[Vercel AI Gateway release](https://vercel.com/changelog/qwen4-35b-a3b-now-available-on-ai-gateway)
documents `alibaba/qwen4-35b-a3b`. Both map to the existing canonical
`qwen4-35b-a3b` model.

## December 7, 2026 audit

The [Model Studio release log](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
lists `qwen-image-3.0`, `qwen4-max`, and `qwen3.8-omni-flash` for Singapore's
global deployment on December 7. The image model first appeared in the August
4 API release log. The [image API reference](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/qwen-image-generation-and-editing-api-reference)
documents generation and editing, optional thinking, up to three reference
images, and up to six outputs. It accepts a variable pixel area of 512² to
2048² and aspect ratios from 1:8 to 8:1. The context therefore has no fixed
size enumeration. Map the selector to Model Studio's workspace-addressed API.

## December 8, 2026 audit

The [Model Studio release log](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
adds Singapore global deployment for `qwen-image-3.0-pro`, `qwen3.7-plus`,
and `qwen3.8-flash`. The [generation and editing API](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/qwen-image-generation-and-editing-api-reference)
documents the Pro model's shared 3.0 limits. The earlier release log dates
its initial API availability to August 6.

The native cards verify [`qwen-audio-3.1-tts-next`](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-tts-next),
[`qwen-audio-3.1-asr-flash`](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-asr-flash),
and [`qwen-audio-3.1-asr-flash-filetrans`](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-asr-flash-filetrans).
All three now have active `qwen/`-prefixed routes in the OpenRouter
[speech](https://openrouter.ai/api/v1/models?output_modalities=speech)
and [transcription](https://openrouter.ai/api/v1/models?output_modalities=transcription)
lists. The native TTS Next accepts reference audio while the OpenRouter
route advertises text input.

## December 9, 2026 audit

The [Model Studio release log](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
lists `qwen-audio-3.1-understanding` in Singapore on December 8. The
[model card](https://docs.qwencloud.com/models/qwen-audio-3-1-understanding)
documents text and audio input, text output, and 64K token limits. The
[Model Studio audio reference](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/audio-understanding)
places it on the workspace-addressed audio endpoint.

The same release log adds Singapore global scope for `qwen3.7-text-embedding`,
originally listed on July 31. [Model Studio](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/embedding)
and [QwenCloud](https://docs.qwencloud.com/developer-guides/embeddings/embedding)
document the selector with 1,024 default dimensions, selectable dimensions
from 256 to 2,560, and a 128,000-token batch ceiling.

## December 16, 2026 audit

[OpenRouter](https://openrouter.ai/qwen/qwen3.8-flash-next) lists
`qwen/qwen3.8-flash-next` for the existing
[Qwen3.8 Flash Next checkpoint](https://huggingface.co/Qwen/Qwen3.8-Flash-Next).
Its [endpoint list](https://openrouter.ai/api/v1/models/qwen/qwen3.8-flash-next/endpoints)
confirms an active Featherless endpoint. Model Studio's `qwen3.8-flash`
continues to have its own selector.

## December 17, 2026 audit

The OpenRouter [endpoint list](https://openrouter.ai/api/v1/models/qwen/qwen3.8-flash-next/endpoints)
returned no endpoints for `qwen/qwen3.8-flash-next`, and the selector was
absent from the active model list. Removed the provider mapping and preserved
the public Flash Next checkpoint.

## December 30, 2026 audit

[QwenCloud's December 30 release notes](https://docs.qwencloud.com/changelog/models)
and [Model Studio's release notes](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
list `qwen-image-3.5`. The [Model Studio API reference](https://www.alibabacloud.com/help/en/model-studio/qwen-image-generation-and-editing-api-reference)
documents text-to-image, image editing with up to ten references, RGBA support
and up to six outputs. The [Token Plan notice](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/token-plan-product-updates)
confirms the same selector. [fal's catalog](https://fal.ai/explore) documents
separate `alibaba/qwen-image-3.5/edit` and
`alibaba/qwen-image-3.5/text-to-image` endpoints. The editing route maps to
the unified model and the text-only route has a narrower capability record.

## December 31, 2026 audit

The December 30 [Model Studio release notes](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
and [QwenCloud changelog](https://docs.qwencloud.com/changelog/models)
list `qwen-audio-4-live`, `qwen-audio-4-tts`, `qwen-audio-4-asr` and
`qwen-audio-4-asr-streaming`. The [Live guide](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live)
documents text and audio, native task delegation with tools, and the
workspace-specific WebSocket path. The [TTS card](https://docs.qwencloud.com/models/qwen-audio-4-tts)
specifies text input and speech output. Voice cloning is set up separately.
The [HTTP ASR guide](https://docs.qwencloud.com/api-reference/speech-recognition/qwen-audio-asr/http-api)
covers recordings up to five minutes, and the [real-time ASR guide](https://docs.qwencloud.com/developer-guides/speech/asr-realtime)
covers the streaming selector. Use the protocol-specific service URLs rather
than assuming these are chat completions models.

[Runware's December 30 launch](https://runware.ai/docs/changelog/models/2026)
documents `alibaba:qwen-image@3.5`,
`alibaba:qwen-audio@3.1-asr-flash-filetrans`,
`alibaba:qwen-audio@3.1-tts-flash` and `alibaba:qwen-audio@3.1-tts-next`.
Its TTS Next documentation also establishes reference-video input for
sound generation.

## January 1, 2027 audit

[Runware's December 31 launch](https://runware.ai/docs/changelog/models/2026)
documents `alibaba:qwen-audio@4-tts` and `alibaba:qwen-audio@4-asr`. Map them
to the existing Qwen-Audio 4 TTS and ASR models. Runware provides route-specific
inputs for voice and style references and can extract an audio track from
a video for transcription.

## January 2, 2027 audit

QwenCloud's [December 31 model updates](https://docs.qwencloud.com/changelog/models)
and [OpenAI-compatible embedding reference](https://docs.qwencloud.com/api-reference/text-embedding/openai-embedding)
establish `qwen3.7-text-embedding` in Beijing and in Global workspaces in
Frankfurt, Hong Kong, Tokyo and Virginia. The
[regions guide](https://docs.qwencloud.com/developer-guides/getting-started/regions)
lists the separate hosts and region-specific keys. Singapore was already
mapped. Global workspace availability does not establish availability in
the local-only scopes.
