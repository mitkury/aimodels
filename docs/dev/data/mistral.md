# Mistral

Official sources:

- Models overview and specifications: https://docs.mistral.ai/models
- OCR 4 model card:
  https://docs.mistral.ai/models/model-cards/ocr-4-0
- API model list: https://docs.mistral.ai/api/endpoint/models
- Release notes: https://docs.mistral.ai/resources/changelogs

To list the models available to an API key:

```bash
curl https://api.mistral.ai/v1/models \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

## September 9, 2026 audit

The [OCR 4.1 model card](https://docs.mistral.ai/models/model-cards/ocr-4-1)
and [changelog](https://docs.mistral.ai/resources/changelogs) establish
`mistral-ocr-4-1`, with `mistral-ocr-4` and `mistral-ocr-latest`
aliases. July 16 is the initial release; August 31 general availability must
not replace it. This is a missing older release found during the September
audit. Document annotations support structured JSON, but do not imply chat
or function calls. Exact token limits remain unknown.

## November 2, 2026 audit

The [Large 4 card](https://docs.mistral.ai/models/mistral-large-4-0)
documents `mistral-large-4` and alias `mistral-large-4-0`, an October 6 API
preview, 1M context, vision, reasoning, structured output and tools.
[Published weights](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)
now establish the Mistral Ecosystem Open-Weight License, recorded as
`mistral-ecosystem`. Output ceiling is unspecified. Timestral forecasting is
deferred because the catalog does not yet model its task and context units.

## November 4, 2026 audit

The [October 20 changelog](https://docs.mistral.ai/resources/changelogs) and
the [Mini Transcribe](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-0),
[Small Transcribe](https://docs.mistral.ai/models/voxtral-small-transcribe-3-0),
[Realtime Transcribe](https://docs.mistral.ai/models/voxtral-mini-transcribe-realtime-3-0),
and [TTS](https://docs.mistral.ai/models/voxtral-mini-tts-3-0) cards establish
four missing Voxtral 3 Public Preview API models. Offline transcription has
32K token context; realtime and TTS ceilings remain unspecified. TTS accepts
reference audio for [voice cloning](https://docs.mistral.ai/studio/audio/text-to-speech/voice-cloning).

Keep the transcription models limited to audio input and text output: the
[current speech guide](https://docs.mistral.ai/studio/audio/speech-to-text/overview)
still directs chat, translation, and function-calling use cases to Voxtral 2
at launch. The TTS overview mentions a separate realtime selector, but the
[connection guide](https://docs.mistral.ai/studio/audio/text-to-speech/speak-in-realtime)
uses `voxtral-mini-tts-3-0` for realtime too; no additional model or response-only
snapshot ID is inferred from that conflict. Aliases whose future reassignment
is discussed in the migration guide are also left unset.

The September 29 changelog explicitly retires `mistral-ocr-4-0` on September
30. Keep its historical record and exclude it from Mistral-native availability.
The same changelog establishes Mistral-hosted GLM 5.3 and GLM 5.3 Flash;
map their Z.ai canonical IDs to `zai-glm-5-3` and `zai-glm-5-3-flash`.
GLM 5.2 is not included: its Mistral endpoint retired on October 31.

## November 9, 2026 audit

The [model lifecycle table](https://docs.mistral.ai/models) lists Small and Large
24.02, Medium 23.12, Mistral 7B, and Mixtral 8x7B as retired. Remove the old
catalog entries. The original `mistral-medium` selector had already been
deprecated in the [2024 changelog](https://docs.mistral.ai/resources/changelogs).

The [DeepSeek 1017 model card](https://docs.mistral.ai/models/deepseek-v4-flash-1017)
documents Mistral's `deepseek-v4-1-flash-1017` route and a 128K output cap.
The catalog keeps the native DeepSeek limit on the shared record.

## December 1, 2026 audit

Mistral's [November 30 announcement](https://mistral.ai/news/mistral-multimodal-embed)
and [Apache 2.0 checkpoint](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B)
establish Clipstral as a text, image and video encoder returning normalized
1,024-dimensional vectors. The [weight commit](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/commit/06ba5d8be128acf4e0d8b429d4e1f356e8e4460e)
contains the checkpoint and inference code. The
[model card](https://docs.mistral.ai/models/mistral-multimodal-embed)
documents no fixed text context limit. No hosted selector was verified.

## December 18, 2026 audit

The [December 17 API release notes](https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview)
establish Public Preview for `mistral-5-nano` and `mistral-5-flash`. The
[Nano card](https://docs.mistral.ai/models/mistral-5-nano) and
[Flash card](https://docs.mistral.ai/models/mistral-5-flash) list the versioned
native aliases `mistral-5-0-nano` and `mistral-5-0-flash`. Both accept text
and images, with a 1,048,576-token window and 262,144-token output ceiling.

The matching [Nano weight upload](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/commit/9cd610c3f4de49ebdaed5ca745acee74757713d6)
and [Flash weight upload](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/commit/9f04c09b0444936bcae65aff4709310582a5650a)
publish full checkpoints under the Mistral 5 Ecosystem Open-Weight License.
OpenRouter lists [`mistralai/mistral-5-nano`](https://openrouter.ai/api/v1/models/mistralai/mistral-5-nano/endpoints)
and [`mistralai/mistral-5-flash`](https://openrouter.ai/api/v1/models/mistralai/mistral-5-flash/endpoints).
[Vercel AI Gateway](https://vercel.com/changelog/mistral-5-flash-and-nano-now-available-on-ai-gateway)
uses `mistral/mistral-5-nano` and `mistral/mistral-5-flash`.

## December 20, 2026 audit

Ollama's local catalog lists [`mistral-5-nano`](https://ollama.com/library/mistral-5-nano/tags)
and [`mistral-5-flash`](https://ollama.com/library/mistral-5-flash/tags).
Both selectors resolve to downloadable default model manifests in the Ollama
registry.

## December 22, 2026 audit

The [December 21 release](https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family)
establishes four Voxtral 3.1 preview selectors. The [Mini](https://docs.mistral.ai/models/voxtral-mini-transcribe-3-1)
and [Small](https://docs.mistral.ai/models/voxtral-small-transcribe-3-1)
offline transcription cards list 64K context. Realtime and TTS limits are
left unspecified. The [Vercel model list](https://ai-gateway.vercel.sh/v1/models)
uses `mistral/` and a `-3.1` suffix for all four. OpenRouter's
[transcription](https://openrouter.ai/api/v1/models?output_modalities=transcription)
and [speech](https://openrouter.ai/api/v1/models?output_modalities=speech)
lists verify the two offline transcription models, their separate `:batch`
selectors, and Mini TTS.

## January 2, 2027 audit

Mistral's [model lifecycle table](https://docs.mistral.ai/models) dates the
retirement of `codestral-2508` and `codestral-latest` to December 31.
Neither selector was mapped on GitHub main.
