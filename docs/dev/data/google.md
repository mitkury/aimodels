# Google

Official sources:

- Gemini API models:
  https://ai.google.dev/gemini-api/docs/models
- Gemini 3.6 Flash:
  https://ai.google.dev/gemini-api/docs/models/gemini-3.6-flash
- Gemini 3.5 Flash-Lite:
  https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite
- Gemini 3.7 Flash:
  https://ai.google.dev/gemini-api/docs/models/gemini-3.7-flash
- Gemini Robotics ER 2:
  https://ai.google.dev/gemini-api/docs/models/gemini-robotics-er-2-preview
- Gemini Robotics ER 2 Streaming:
  https://ai.google.dev/gemini-api/docs/models/gemini-robotics-er-2-streaming-preview
- Gemini API release notes:
  https://ai.google.dev/gemini-api/docs/changelog
- Gemini API model-list endpoint:
  https://ai.google.dev/api/models#method:-models.list
- Vertex AI generative model release notes:
  https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes

The July 30, 2026 release notes establish the two Robotics ER 2 endpoint IDs,
their multimodal inputs, and function calling. Their model pages publish a
131,072-token input limit and 65,536-token output limit. The August 13 release
notes and model page establish the stable `gemini-3.7-flash` ID and limits.

## September 9, 2026 audit

- [Gemini 3.8 Flash](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash):
  1,048,576 input tokens, 65,536 output tokens; text, image, audio, and video
  inputs, with text output, thinking, tools, and structured output.
- [Gemini 3.5 Transcribe](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-transcribe):
  separate unary and live API IDs. The unary limit is one hour, or 30 minutes
  with diarization/timestamps. Do not inherit that duration onto live sessions.
- [Gemini Omni Flash](https://ai.google.dev/gemini-api/docs/models/gemini-omni-flash):
  current ID `gemini-omni-1.1-flash`; text/image/video input and video output.
  Its documented input context is 1,048,576 tokens. The schema does not encode
  video duration or output resolution alongside token context.
- [Music generation](https://ai.google.dev/gemini-api/docs/music-generation):
  `lyria-3.5` accepts text/images and produces music and lyrics. No exact
  duration ceiling is recorded.
- [Changelog](https://ai.google.dev/gemini-api/docs/changelog):
  Transcribe August 26, Omni 1.1 August 27, Flash 3.8 September 2, and
  Lyria 3.5 September 3.

## September 16, 2026 audit

The [September 15 release notes](https://ai.google.dev/gemini-api/docs/changelog)
announce [Gemini 3.8 Live](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-live)
and [Live Extended Thinking](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-live-extended-thinking).
Both accept text, images, audio, and video, with 131,072 input tokens and 65,536
output tokens. Both support thinking and function calling, but not structured
JSON output. Audio is the response modality; text output is available through
audio transcription, not a standalone text-only response mode.

The two callable IDs are separate records: the default Live model has interleaved
reasoning; Extended Thinking exposes background reasoning and async-only tools.
These differences do not require new catalog capability flags. Do not inherit
Flash's one-million-token context or JSON support. Gemini 3.8 Flash was already
present and is not duplicated. Neither Live ID appeared on OpenRouter.

## October 13, 2026 audit

The [October 13 release notes](https://ai.google.dev/gemini-api/docs/changelog)
make [Gemini 4 Argon](https://ai.google.dev/gemini-api/docs/models/gemini-4-argon)
(`gemini-4-argon`) generally available. Its model page lists text, image, video,
audio, and PDF input with text output; function calling, structured outputs,
and thinking (low, medium, high); no Live API. The context window is 1,048,576
tokens, input and output together. Output is not recorded: the model page gives
65,536 tokens by default (more with long decode), while the model-list endpoint
reports an `outputTokenLimit` of 32,768. The September 30 announcement opened
access to a restricted program only, so `releasedAt` is the GA date. Pricing is
on a "What's new in Gemini 4 Argon" page and is not recorded here.

## November 2, 2026 audit

[Nano Banana 2.1](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-2.1)
has text/image/video input and text/image output, with 131,072 input tokens
and 32,768 output tokens. Thinking is supported; function calling and structured
output are not. [Flash TTS](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash-tts)
and [Flash-Lite TTS](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash-lite-tts)
use token limits (8,192 input; 16,384 output), not audio seconds. The
[changelog](https://ai.google.dev/gemini-api/docs/changelog) dates Nano Banana 2.1
to October 6, 2026, and both Flash TTS and Flash-Lite TTS to September 22, 2026.

[EmbeddingGemma 2](https://huggingface.co/google/embeddinggemma-2) is Apache-2.0,
with text/image/audio/video input, 8,192 tokens and 768 default dimensions.
Truncated vectors are deployment options, not separate models. No native Gemini
API selector is established, so explicitly exclude the checkpoint from Google
availability and omit an API release date. Gemini 4 Argon was already added;
this audit adds its verified OpenRouter route.

## November 4, 2026 audit

[Gemini Embedding 2](https://ai.google.dev/gemini-api/docs/models/gemini-embedding-2)
has a stable Gemini API ID, an 8,192-token input limit and multimodal inputs.
The [embedding guide](https://ai.google.dev/gemini-api/docs/embeddings) specifies
3,072 default dimensions; the [April 22 release notes](https://ai.google.dev/gemini-api/docs/changelog)
establish GA. Keep the preview as a historical record, not an alias.

The [Gemini API shutdown schedule](https://ai.google.dev/gemini-api/docs/deprecations)
establishes these completed retirements for cataloged IDs:

| Shutdown | Models excluded from native Gemini availability |
| --- | --- |
| 2025-11-10 | `imagen-3.0-generate-002` |
| 2025-11-12 | `veo-3.0-generate-preview` |
| 2025-12-02 | `gemini-2.5-pro-preview-06-05` |
| 2026-01-14 | `text-embedding-004` |
| 2026-02-17 | `gemini-2.5-flash-preview-09-2025` |
| 2026-03-09 | `gemini-3-pro-preview` |
| 2026-03-31 | `gemini-2.5-flash-lite-preview-09-2025` |
| 2026-05-25 | `gemini-3.1-flash-lite-preview` |
| 2026-06-01 | `gemini-2.0-flash`, `gemini-2.0-flash-lite` |
| 2026-06-25 | `gemini-3.1-flash-image-preview`, `gemini-3-pro-image-preview` |
| 2026-06-30 | `veo-2.0-generate-001`, `veo-3.0-generate-001`, `veo-3.0-fast-generate-001` |
| 2026-08-10 | `gemini-embedding-2-preview` |
| 2026-08-17 | `imagen-4.0-generate-001`, `imagen-4.0-ultra-generate-001`, `imagen-4.0-fast-generate-001` |
| 2026-10-22 | `veo-3.1-generate-preview`, `veo-3.1-fast-generate-preview`, `veo-3.1-lite-generate-preview`, `gemini-omni-flash-preview` |

These are Gemini API exclusions, not claims about Vertex availability. Keep
intrinsic records and models with future shutdown dates. Gemini 3.5/3.7 Flash
remain callable through automatic routing. Managed-agent codes are left out of
the intrinsic model catalog; they select an agent harness through Interactions.

## November 9, 2026 audit

The [November 5 release notes](https://ai.google.dev/gemini-api/docs/changelog)
and [model page](https://ai.google.dev/gemini-api/docs/models/gemini-omni-flash)
establish the stable Gemini Omni 1.2 Flash API ID, 131,072 input tokens,
65,536 output tokens, and text/image/video inputs with video and text outputs.
The audio is part of the generated video. The Omni 1.1 selector continues
serving 1.1 until Google's December 3 redirect.

Remove the retired `text-embedding-004` record. The January 14 release notes
confirm its shutdown. [Gemini 4 Carbon](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-october-2026/)
is still in restricted pre-release testing, with no verified Gemini API ID.

## November 12, 2026 audit

The [Gemini API changelog](https://aistudio.google.com/docs/changelog) dates
Carbon to November 10, Decision 1 to November 11, and Hydrogen to November 12.
The [model catalog](https://aistudio.google.com/docs/models) lists 1M context
and 65K default output for both Gemini 4 models. The
[Carbon model card](https://aistudio.google.com/docs/models/gemini-4-carbon)
gives the exact context and standard synchronous limits. Both models support
long decode beyond that standard output limit. OpenRouter lists both IDs.

[Gemini Decision 1](https://aistudio.google.com/docs/decisions-api) accepts
text, images, audio, and video. The 262,144-token limit includes all questions
and their shared input. The Decisions API returns scores in a fixed response
structure and generates zero output tokens.

## November 17, 2026 audit

[OpenRouter](https://openrouter.ai/google/gemini-decision-1) now offers
`google/gemini-decision-1` on its Decisions API.

## November 18–19, 2026 releases

The [Gemini API changelog](https://aistudio.google.com/docs/changelog) dates
`gemini-4-neon` to November 18 and `genie-4` to November 19. The
[Neon model page](https://aistudio.google.com/docs/models/gemini-4-neon)
specifies a unified 1,048,576-token context and a default synchronous output
limit of 65,536 tokens. Long decode can extend the output beyond that default.
The [OpenRouter model list](https://openrouter.ai/api/v1/models) confirms
`google/gemini-4-neon`.

The December 14 audit verified the separate
[OpenRouter batch selector](https://openrouter.ai/google/gemini-4-neon:batch)
`google/gemini-4-neon:batch` in the model list and its
[endpoint API](https://openrouter.ai/api/v1/models/google/gemini-4-neon:batch/endpoints).
This serves the same model via OpenRouter's Batches API, with a
943,718-token output limit on the listed endpoint. The
[Gemini API model page](https://aistudio.google.com/docs/models/gemini-4-neon)
uses `gemini-4-neon` for native batch requests.

[Genie 4](https://deepmind.google/models/model-cards/genie-4/) takes text,
reference images, and interactive controls. The paid Gemini API streams the
generated world as 720p video at up to 24 frames per second with synchronized
audio. The changelog also documents text output billing. Use Live Interactions
(`v1beta`), where the [Google Gemini cookbook](https://github.com/google-gemini/cookbook)
uses the resource name `models/genie-4`. No exact token ceiling is recorded.

## November 22, 2026 audit

[Gemini 2.5 Flash TTS Preview](https://ai.google.dev/gemini-api/docs/models/gemini-2.5-flash-preview-tts)
and [Gemini 2.5 Pro TTS Preview](https://ai.google.dev/gemini-api/docs/models/gemini-2.5-pro-preview-tts)
use the native selectors `gemini-2.5-flash-preview-tts` and
`gemini-2.5-pro-preview-tts`. Both accept text and return audio, with an
8,192-token input limit and a 16,384-token output limit. OpenRouter lists the
separate serving IDs [`google/gemini-2.5-flash-tts`](https://openrouter.ai/google/gemini-2.5-flash-tts)
and [`google/gemini-2.5-pro-tts`](https://openrouter.ai/google/gemini-2.5-pro-tts)
on its audio speech endpoint. Do not infer a creator release date from the
OpenRouter route-listing date.

## November 23, 2026 Neon for cyber

The [Agent Platform release notes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes)
make `gemini-4-neon-cyber-permissive` generally available on November 23 for
defensive cybersecurity workloads approved through the Fairwind allowlist.
The [model page](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon)
states that it otherwise shares Neon's modalities, unified 1,048,576-token
limit, thinking levels, computer use, and supported regions. The
[developer guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-neon)
documents `aiplatform.googleapis.com` GenerateContent requests.

This restricted selector is not a Gemini Developer API route. Exclude it from
the `generativelanguage.googleapis.com` provider and map it only to the Gemini
Enterprise Agent Platform provider.

## December 1, 2026 audit

The [Gemini API deprecation schedule](https://ai.google.dev/gemini-api/docs/deprecations)
routes `gemini-2.5-pro` to `gemini-3.8-flash` and `gemini-2.5-flash`
to `gemini-3.5-flash-lite` from December 1. Retain the old model records
and use the replacement selectors for current mappings. OpenRouter's
[model list](https://openrouter.ai/api/v1/models?output_modalities=all)
omits both old stable routes and their endpoints return no providers.

## December 3, 2026 audit

The [Gemini API release notes](https://ai.google.dev/gemini-api/docs/changelog#12-02-2026)
establish the December 2 release of `gemini-4-live` and `gemini-4-live-translate`
on the Gemini Live API. The [Live model card](https://aistudio.google.com/docs/models/gemini-4-live.md)
documents 131,072 input tokens and 65,536 output tokens, audio and text
output, configurable background reasoning, and asynchronous tools.
The [Translate API card](https://aistudio.google.com/docs/models/gemini-4-live-translate.md)
documents 16,384 input tokens and 32,768 output tokens, with speech input,
translated speech, and transcript output. Use the limits for the public API.

Google also announced that `gemini-4-argon` will route to `gemini-4-carbon`
on December 15. Argon's native mapping remains active before that date.

## December 4, 2026 audit

The [Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog)
states that Google began routing `gemini-omni-1.1-flash` requests to
`gemini-omni-1.2-flash` on December 3. Exclude the old model from native
availability and keep its historical record. OpenRouter's
[endpoint list](https://openrouter.ai/api/v1/models/google/gemini-omni-1.1-flash/endpoints)
still lists the old serving selector with an active endpoint.

## December 9, 2026 audit

The [Gemini API changelog](https://aistudio.google.com/docs/changelog#12-08-2026)
dates paid-tier GA for `gemini-nano-banana-3` to December 8. The
[Gemini API card](https://aistudio.google.com/docs/models/gemini-nano-banana-3.md)
documents text, image, and video input, text and image output, configurable
thinking, 131,072 input tokens, and 65,536 output tokens. It also documents
transparent PNGs, layer decomposition, SVG output, and image output up to 8K.
The [Google Cloud model card](https://docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3)
confirms the same selector. [OpenRouter](https://openrouter.ai/api/v1/models/google/gemini-nano-banana-3/endpoints)
and [Vercel](https://vercel.com/changelog/gemini-nano-banana-3-now-available-on-ai-gateway)
serve `google/gemini-nano-banana-3`. Nano Banana 2.1 remains available.

The same changelog schedules `lyria-realtime-exp` to shut down on December 15.
This selector has no existing catalog mapping to remove.

## December 11, 2026 audit

The [December 10 Gemini API release notes](https://aistudio.google.com/docs/changelog#12-10-2026)
establish `gemini-transcribe-1` for Interactions and GenerateContent and
`gemini-transcribe-live-1` for Gemini Live. The
[batch model card](https://aistudio.google.com/docs/models/gemini-transcribe-1.md)
documents eight hours per recording, a 15-minute limit with diarization, and
1,048,576 input and 262,144 output tokens. The
[streaming model card](https://aistudio.google.com/docs/models/gemini-transcribe-live-1.md)
documents 10 minutes per session and 32,768 input and 8,192 output tokens.
Both return text transcripts. The [Google Cloud model card](https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1)
lists the same selectors. Vercel serves
[`google/gemini-transcribe-1`](https://vercel.com/ai-gateway/models/google/gemini-transcribe-1)
and [`google/gemini-transcribe-live-1`](https://vercel.com/ai-gateway/models/google/gemini-transcribe-live-1).

## December 15, 2026 audit

The [Gemini lifecycle notice](https://aistudio.google.com/docs/deprecations#gemini-4-models)
redirects the native `gemini-4-argon` selector to `gemini-4-carbon` on
December 15. Exclude Argon from the native provider while retaining the model
record and independently listed third-party availability.

## December 16, 2026 audit

The [December 15 Gemini API changelog](https://aistudio.google.com/docs/changelog#12-15-2026)
introduces paid-tier `lyria-4` and `gemini-decision-2` through `v1beta`.
The [Lyria API card](https://aistudio.google.com/docs/models/lyria-4.md)
documents 1,048,576 input tokens, 65,536 output tokens, text and instrumental
audio inputs, and stereo audio plus song-plan and lyric output. OpenRouter
lists [`google/lyria-4`](https://openrouter.ai/api/v1/models/google/lyria-4/endpoints).

The [Decision 2 API card](https://aistudio.google.com/docs/models/gemini-decision-2.md)
documents the same 262,144-token input ceiling and zero generated output
tokens as Decision 1. [Gemini on Google Cloud](https://docs.cloud.google.com/gemini/platform/models/gemini/decision)
offers `gemini-decision-2` in Preview, and OpenRouter lists
[`google/gemini-decision-2`](https://openrouter.ai/api/v1/models/google/gemini-decision-2/endpoints)
on its Decisions API. Decision 1 remains available.

## December 17, 2026 audit

The [December 16 Gemini API release notes](https://aistudio.google.com/docs/changelog#12-16-2026)
list `gemini-live-1` and `gemini-live-duplex-1` on the Free and Paid tiers.
[Live 1](https://aistudio.google.com/docs/models/gemini-live-1.md) supports
both Live Interactions and BidiGenerateContent, with 131,072 input and 65,536
output tokens. [Live Duplex 1](https://aistudio.google.com/docs/models/gemini-live-duplex-1.md)
uses the v1beta Live Interactions endpoint only. It streams audio and video in
and audio and transcripts out. Its session context is compacted automatically,
with no fixed token ceiling published.

[Vercel AI Gateway](https://vercel.com/changelog/gemini-live-1-and-gemini-live-duplex-1-now-available-on-ai-gateway)
offers both models through its realtime API as `google/gemini-live-1` and
`google/gemini-live-duplex-1`.

## December 18, 2026 audit

[Google's release](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)
and the [EmbeddingGemma for Biomedicine card](https://huggingface.co/google/embeddinggemma-biomed)
identify `google/embeddinggemma-biomed`. It emits normalized 768-dimensional
embeddings and uses an 8,192-token context. The model card documents text,
image, and inherited unadapted audio inputs. The repository lists weights
and requires accepting the Health AI Developer Foundations terms before
downloading. The gated revision history could not be read without credentials.

[Google Cloud's endpoint catalog](https://docs.cloud.google.com/gemini/platform/resources/locations)
and [live model guide](https://docs.cloud.google.com/gemini/platform/models/guides/gemini-3-8-live)
verify `gemini-3.8-live` on Gemini Enterprise Agent Platform with optional
synchronized avatar video output. The existing Extended Thinking record
retains its previously verified modalities.

## December 19, 2026 audit

The [December 18 Gemini API changelog](https://aistudio.google.com/docs/changelog#12-18-2026)
and [Helium card](https://aistudio.google.com/docs/models/gemini-helium)
verify `gemini-helium` for Interactions and GenerateContent. It accepts text,
image, video, audio, and documents. Its shared context is 1,048,576 tokens,
with a 65,536-token default output cap and a higher configurable cap subject
to the shared context. [Google Cloud](https://docs.cloud.google.com/gemini/platform/models/gemini/helium)
also lists `gemini-helium`. Hydrogen remains listed.

[OpenRouter's standard route](https://openrouter.ai/api/v1/models/google/gemini-helium/endpoints)
and [batch route](https://openrouter.ai/api/v1/models/google/gemini-helium:batch/endpoints)
use `google/gemini-helium` and `google/gemini-helium:batch`. The batch
endpoint advertises 65,536 output tokens. Native Batch uses the same
canonical model ID. [Vercel AI Gateway](https://vercel.com/changelog/gemini-helium-now-available-on-ai-gateway)
uses `google/gemini-helium`.

## December 24, 2026 audit

[Databricks Unity Gateway](https://docs.databricks.com/aws/en/machine-learning/foundation-model-apis/supported-models#google-gemini-helium) documents `system.ai.gemini-helium`.

[LiveKit Inference](https://docs.livekit.io/agents/models/decision/) serves `google/gemini-decision-2`.

## December 28, 2026 audit

OpenRouter's December 28 retirement listings cover
[`google/gemini-3-pro-image-preview`](https://openrouter.ai/google/gemini-3-pro-image-preview),
[`google/gemini-3.1-flash-image-preview`](https://openrouter.ai/google/gemini-3.1-flash-image-preview),
[`google/gemini-3.1-flash-lite-preview`](https://openrouter.ai/google/gemini-3.1-flash-lite-preview),
and [Gemini 2.5 Pro Preview 06-05](https://openrouter.ai/models?fmt=table&supported_parameters=temperature)
(`google/gemini-2.5-pro-preview`). The
[live model list](https://openrouter.ai/api/v1/models?output_modalities=all)
omits all four, and their endpoint lookups return HTTP 404.
The stable 3 Pro Image, 3.1 Flash Image, and 3.1 Flash Lite routes
remain available.

## December 31, 2026 audit

[Runware's December 28–30 changelog](https://runware.ai/docs/changelog/models/2026)
documents `google:gemini-transcribe@1`, `google:lyria@4` and
`google:gemini@3.8-flash-lite-tts` in its serving API.
