# StepFun

Official sources:

- Step 3.7 Flash release: https://static.stepfun.com/blog/step-3.7-flash/
- Hosted API example:
  https://platform.stepfun.com/docs/zh/api-reference/chat/chat-completion-create
- Open-weight model card: https://huggingface.co/stepfun-ai/Step-3.7-Flash
- Platform agreement and company identity:
  https://platform.stepfun.com/legal/user-agreement.html

The StepFun API ID is canonical. The downloadable checkpoint ID is a deployment
identifier, not an alias accepted by the hosted API. The official model card
establishes the Apache 2.0 license, 256K context, multimodal input, reasoning,
and tool calling.

## September 9, 2026 audit

First-party guides establish four distinct API IDs:

- [Chat](https://platform.stepfun.com/docs/zh/guides/models/stepaudio-2.5-chat):
  audio/text input and text output.
- [Realtime](https://platform.stepfun.com/docs/zh/guides/models/stepaudio-2.5-realtime):
  text/audio input and audio output; no text-output promise inferred.
- [TTS](https://platform.stepfun.com/docs/zh/guides/models/stepaudio-2.5-tts):
  text-to-speech with a 1,000-character input limit, not 1,000 tokens.
- [ASR](https://platform.stepfun.com/docs/zh/guides/models/stepaudio-2.5-asr):
  audio-to-text transcription.

The guides' request examples supply the canonical selectors. No initial
release dates or exact audio/chat context ceilings were established.

## November 2, 2026 audit

The [Step 5 API guide](https://platform.stepfun.ai/docs/en/guides/models/step-5-preview)
establishes `step-5-preview`, text/image/video input, thinking, tools, JSON
mode/schema, 1M context and a 64K hosted output ceiling. Prefer that hosted
limit over the checkpoint card's 1M output claim or the request parameter's
`INF` default. The [checkpoint license](https://huggingface.co/stepfun-ai/Step-5-Preview/blob/main/LICENSE.txt)
is StepFun Model License 1.0, recorded as `stepfun-model-1.0`. OpenRouter has
`stepfun/step-5-preview`. No API launch day is inferred from the October 15
weight release.

## December 1, 2026 audit

The [Step 5 API guide](https://platform.stepfun.ai/docs/en/guides/models/step-5)
documents the production selector `step-5`, text/image/video input, a
one-million-token context and a 64,000-token output limit. It supports
adjustable thinking, tools and JSON schema. [OpenRouter](https://openrouter.ai/stepfun/step-5)
and [Vercel AI Gateway](https://vercel.com/ai-gateway/models/stepfun/step-5)
serve it as `stepfun/step-5`. The Preview remains independently listed.

## December 3, 2026 audit

OpenRouter's [preview endpoint response](https://openrouter.ai/api/v1/models/stepfun/step-5-preview/endpoints)
now lists no providers. The production `stepfun/step-5` route remains active.

## December 4, 2026 audit

The [Together changelog](https://docs.together.ai/docs/changelog)
lists production Step 5 as `stepfun-ai/Step-5` on serverless, with
1,048,576 context tokens, text and image input, and function calling.

## December 15, 2026 audit

[StepFun's synthesis guide](https://platform.stepfun.ai/cookbook/stepaudio-3-tts)
uses `stepaudio-3-tts` on its speech synthesis API. Its
[ASR API reference](https://platform.stepfun.ai/docs/en/api-reference/audio/asr-sse)
uses `stepaudio-3-asr-max` at `/v1/audio/asr/sse`.
OpenRouter's APIs list active
[StepFun speech synthesis](https://openrouter.ai/api/v1/models/stepfun/stepaudio-3-tts/endpoints)
and [transcription endpoints](https://openrouter.ai/api/v1/models/stepfun/stepaudio-3-asr-max/endpoints)
with the respective `stepfun/stepaudio-3-tts` and `stepfun/stepaudio-3-asr-max`
selectors. December 15 is OpenRouter listing evidence.

## December 19, 2026 audit

The [StepAudio 3 release notice](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release)
dates general availability to December 18 and verifies `stepaudio-3-chat`,
`stepaudio-3-realtime`, `stepaudio-3-gen`, and `stepaudio-3-music`. The
[Chat and Realtime guide](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime)
distinguishes audio and text input with text-only replies from the
full-duplex API. The respective
[Gen](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-gen) and
[Music](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-music)
cards document text/audio inputs and audio output. The preview selectors are
scheduled to stop working on December 31 (UTC+8).
