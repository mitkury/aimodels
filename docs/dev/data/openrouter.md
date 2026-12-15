# OpenRouter

## Official sources

- Model-list endpoint: <https://openrouter.ai/api/v1/models>
- API documentation: <https://openrouter.ai/docs/api/reference/list-available-models>

## Provider mapping notes

OpenRouter availability and IDs were reconciled against the model-list endpoint
on 2026-07-31. Keep creator entries explicit: a creator releasing a model does
not imply that OpenRouter exposes it.

Provider IDs often use a creator namespace plus the canonical ID, but not
always. Anthropic snapshot IDs and Google preview IDs can require explicit
`idOverrides`. Realtime, Computer Use, and retired preview models should not be
included unless they appear in OpenRouter's model-list response.

## September 9, 2026 additions

The [live model list](https://openrouter.ai/api/v1/models) confirms Astra,
Fable 5.1, Gemini 3.8 Flash, Muse Spark 1.1–1.3, Qwen Max 0902/Flash/27B,
DeepSeek V4 Flash Vision Experimental, GLM-5.3/Flash, and Hy4 Preview.

Preserve provider spellings such as `anthropic/claude-fable-5.1`,
`qwen/qwen3.8-27b`, `z-ai/glm-5.3`, and `tencent/hy4-preview`.
Replace the obsolete Qwen Max preview mapping with the explicitly listed
`qwen/qwen3.8-max-0902`; do not reinterpret it as the open-weight Max
checkpoint. Mythos 5.1, the new image/transcription endpoints, and Qwen Flash
Next were not added to this provider without listing evidence. This is a
scoped availability update, not a fresh certification of every older mapping.

## September 10, 2026 availability check

Rechecked all 76 configured provider IDs against the live model-list endpoint.
`google/gemma-3n-e4b-it` was absent and was removed from OpenRouter availability.
The remaining 75 IDs were listed. The canonical Gemma record remains in the
catalog; absence from this provider does not establish retirement of the model.

## September 16, 2026 additions

The [live model list](https://openrouter.ai/api/v1/models) includes
`deepseek/deepseek-v4.1-flash`. Map canonical `deepseek-flash` to that
provider-specific ID. The older `deepseek/deepseek-v4-flash-vision-exp`
remains listed, so DeepSeek's native retirement must not automatically remove
its OpenRouter availability.

The two Gemini 3.8 Live IDs, GPT-Live 1, and North Small Translate were absent.
Gemini 3.8 Flash remains listed. New `~...-latest` routes and `:batch`
routes are provider routing/billing variants, not new canonical models.
Other recent listings from creators outside the current catalog were left for
a separate creator-onboarding audit.

## November 2, 2026 audit

Checked the live [model list](https://openrouter.ai/api/v1/models) on
November 2. Added explicit routes for the new GPT, Claude 5.5, Gemini Argon and
Nano Banana, Meta, Omni Flash, MiniMax, Mistral, Super VL, MiMo, Grok, Step,
Kimi, and GLM FlashX records. Route names and creator IDs often differ:
translate with `idFor`/`fromProviderId`, never by concatenating creator and ID.
Free, batch and pro serving routes are not automatically new canonical models.
No listing timestamp is treated as a creator's public API release date.

## November 4, 2026 reconciliation

Compared every configured route with the current
[model-list endpoint](https://openrouter.ai/api/v1/models). Removed the absent
`openai/o4-mini`, `anthropic/claude-opus-4`, and `anthropic/claude-sonnet-4`
routes; their canonical records remain available for historical lookup.

Added the independently listed Hy4 and GLM 5.3 FlashX Legal routes, plus
missing availability for cataloged Nova 2 Lite, Cohere Command/North models,
Mistral Medium 3.5/Small 4/Large 3/Ministral 3, Nemotron 3 Ultra/Super/Nano/Nano
Omni, and Llama Guard 4. Exact overrides preserve provider-specific spellings.
North Mini Code and Nano Omni currently have only `:free` listings; those
routes map to existing canonical models rather than creating duplicate models.
The new Voxtral 3 audio endpoints and Nova Multimodal Embeddings were not listed.

## November 9, 2026 reconciliation

The [model list](https://openrouter.ai/api/v1/models) confirms routes for
Fable 5.2, both stable Gemini Omni Flash models, Muse Ember, LFM3-1.7B,
DeepSeek Flash 1017, Qwen3.6 35B A3B, and Ling 3.1 Flash, 3.0 Flash VL, and
3.0 Tiny. Keep provider spellings in the mappings. OpenRouter still lists
GPT-4o, whose canonical record was removed in the catalog cleanup.

## November 12, 2026 audit

The [model list](https://openrouter.ai/api/v1/models) and
[image model list](https://openrouter.ai/api/v1/models?output_modalities=image)
establish routes for Gemini 4 Carbon and Hydrogen, Inkling 2 Small, both
MiniMax H3 Image variants, Seedream 5.5, both GPT Image 2.6 variants, and
ERNIE Light DT 1.0 and Flash Preview. The Flash Preview uses a free-tier
route. Inkling also has a separately listed free route.

## November 17, 2026 audit

Verified public model pages for Qwen 4 Max, Hy4 Flash, HY-World 2.1
Panorama, Seedance 2.5 Flash, Recraft V4.1 Flash V2, Ling 3.2 Flash,
and the Gemini, HeyGen, Perplexity, and Liquid decision models. The
creator notes link the exact route IDs. The catalog maps Recraft to its
standard route and uses the listed free routes for Ling and Perplexity.

Hugging Face's [router documentation](https://huggingface.co/docs/inference-providers/routing)
and [served model list](https://huggingface.co/inference/models) confirm that
the Hugging Face endpoint accepts `Qwen/Qwen3.8-27B`. OpenRouter now powers
Hugging Face's routing. The two public endpoints still take different IDs.

## November 21, 2026 audit

The live [all-modality model list](https://openrouter.ai/api/v1/models?output_modalities=all)
establishes `thinkingmachines/inkling-2-mini`, `radixark/daisyrose-27b`,
`baseten/bison-1`, and `baseten/groundhog-1`. The Baseten routes use the
Decisions API rather than chat completions. The default model-list response
omits decision-output models, so availability checks must request all output
modalities.

`mistralai/pixtral-large-2502` also appeared recently, but Mistral's current
first-party model catalog documents only the deprecated `pixtral-large-2411`.
Do not create a new canonical model from the aggregator route without a direct
creator source establishing that identity.

## November 22, 2026 audit

The live [all-modality model list](https://openrouter.ai/api/v1/models?output_modalities=all)
adds audio-speech routes `google/gemini-2.5-flash-tts` and
`google/gemini-2.5-pro-tts`, plus embedding routes
`perplexity/pplx-embed-v2-context-9b` and
`perplexity/pplx-embed-v2-context-0.6b`. The corresponding creator model pages
establish their canonical identities and intrinsic metadata.

The same list includes `qwen/qwen3-tts-1.7b`, but Qwen's first-party
[model card](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) identifies
separate Base, CustomVoice, and VoiceDesign 1.7B checkpoints and does not
document a creator model with the aggregator's umbrella ID. Keep that route
deferred until its served checkpoint is unambiguous.

## November 23, 2026 audit

[OpenRouter's route page](https://openrouter.ai/qwen/qwen3-tts-1.7b/)
documents nine preset voices. That exact voice set matches Qwen's
[`Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice`](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)
checkpoint, not the separate Base or VoiceDesign variants. Together AI's
independent serving documentation confirms the same model behavior and exact
checkpoint family. This resolves the previous ambiguity, so map
`qwen/qwen3-tts-1.7b` to the CustomVoice checkpoint.

## November 29, 2026 reconciliation

The [all-modality model list](https://openrouter.ai/api/v1/models?output_modalities=all)
and [paid Ling 3.2 Flash endpoints](https://openrouter.ai/api/v1/models/inclusionai/ling-3.2-flash/endpoints)
verify `inclusionai/ling-3.2-flash` through Ant Digital. Its
[free route](https://openrouter.ai/api/v1/models/inclusionai/ling-3.2-flash%3Afree/endpoints)
has no endpoints. [North Mini Code free](https://openrouter.ai/api/v1/models/cohere/north-mini-code%3Afree/endpoints)
also has no endpoints and neither its free nor bare ID appears in the model
list.

## November 30, 2026 reconciliation

The [all-modality model list](https://openrouter.ai/api/v1/models?output_modalities=all)
omits `inclusionai/ling-3.0-tiny`, and its [endpoints response](https://openrouter.ai/api/v1/models/inclusionai/ling-3.0-tiny/endpoints)
lists no active providers. Remove the OpenRouter mapping and preserve the
canonical model and its Ant Ling route.

## December 2, 2026 reconciliation

The [all-modality model list](https://openrouter.ai/api/v1/models?output_modalities=all)
and endpoint responses verify `z-ai/glm-5.4`, `amazon/ergo-1.0`,
`microsoft/azure-llm-speech`, and `scaledown/toolcall:free`. The
[transcription-only list](https://openrouter.ai/api/v1/models?output_modalities=transcription)
also includes Azure LLM Speech.

Neither [paid](https://openrouter.ai/api/v1/models/inclusionai/ling-3.2-flash/endpoints)
nor [free](https://openrouter.ai/api/v1/models/inclusionai/ling-3.2-flash%3Afree/endpoints)
Ling 3.2 Flash has active endpoints. Remove the OpenRouter mapping and retain
the model and its Ant Ling API route.

## December 3, 2026 reconciliation

The [speech list](https://openrouter.ai/api/v1/models?output_modalities=speech)
and model endpoint responses verify `bytedance-seed/seed-audio-1-5`,
`qwen/qwen-audio-3.1-tts-plus`, and `qwen/qwen-audio-3.1-tts-flash`.
The [Flint endpoint list](https://openrouter.ai/api/v1/models/recursive/flint-v1.1%3Afree/endpoints)
confirms the versioned `recursive/flint-v1.1:free` route.

The [Step 5 Preview endpoint list](https://openrouter.ai/api/v1/models/stepfun/step-5-preview/endpoints)
is empty and the selector is absent from the public model list. The
[production Step 5 endpoint](https://openrouter.ai/api/v1/models/stepfun/step-5/endpoints)
remains listed. Retain the preview's model record and remove its
OpenRouter mapping.

## December 4, 2026 reconciliation

The [all-modality list](https://openrouter.ai/api/v1/models?output_modalities=all)
and modality-specific catalogs verify `minimax/minimax-m4`,
`black-forest-labs/flux-3-1-image`, `microsoft/mai-transcribe-2.5`,
`recraft/recraft-v2`, `amazon/rerank-v1`, `cohere/embed-english-v3.0`
and `cohere/embed-multilingual-v3.0`. Each endpoint response lists an
active provider.

## December 5, 2026 reconciliation

The [Qwen4 endpoint list](https://openrouter.ai/api/v1/models/qwen/qwen4-35b-a3b/endpoints)
confirms the active `qwen/qwen4-35b-a3b` route. The modality lists still
include every previously configured OpenRouter route.
[Tinsel Alpha](https://openrouter.ai/stealth/tinsel-alpha) is a callable
experimental selector from an undisclosed creator. Leave it uncataloged
until its creator identity can be verified.

## December 11, 2026 reconciliation

The model pages for [GPT-5 Pro](https://openrouter.ai/openai/gpt-5-pro)
and [d1.2-ultra](https://openrouter.ai/liquid/d1.2-ultra) date their last
provider availability to December 11. Both are absent from the
[all-modality list](https://openrouter.ai/api/v1/models?output_modalities=all)
and have empty endpoint lists. Remove the OpenRouter mappings and retain the
model records.

## December 15, 2026 reconciliation

[OpenRouter's model page](https://openrouter.ai/inclusionai/ling-3.0-flash-vl)
dates the end of availability for `inclusionai/ling-3.0-flash-vl` to
December 15. The [endpoint list](https://openrouter.ai/api/v1/models/inclusionai/ling-3.0-flash-vl/endpoints)
is empty. Remove the OpenRouter mapping and retain the model record.
