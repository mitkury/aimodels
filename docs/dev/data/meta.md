# Meta

Official sources:

- Llama model repository and model cards:
  https://github.com/meta-llama/llama-models
- Llama developer resources: https://developer.meta.com/ai/docs/overview/
- Meta AI Llama announcements: https://ai.meta.com/blog/?page=1&tag=llama
- Meta Model API models: https://dev.meta.ai/docs/models.md
- Muse Spark 1.1 release:
  https://ai.meta.com/blog/introducing-muse-spark-meta-model-api/
- Muse Glimmer documentation: https://dev.meta.ai/docs/muse-glimmer.md
- Muse Glimmer weights and model card:
  https://huggingface.co/meta-models/Muse-Glimmer-30B

Meta's sources establish model identity, lineage, context, and intrinsic
capabilities. Hosted API IDs such as Groq slugs are provider-specific facts:

- Groq model list: https://console.groq.com/docs/models
- Groq deprecations: https://console.groq.com/docs/deprecations

Keep provider slugs in provider mappings. Do not present them as Meta-native
model IDs without evidence from Meta.

Meta Model API exposes `muse-spark-1.1`, `muse-spark-1.2`, and `muse-spark-1.3`. The
`muse-spark-1.2-contributor` selector serves the same 1.2 checkpoint under a
different data-use and pricing tier, so it is an alias rather than another
model record. Muse Glimmer is a separate Apache-2.0 open-weight model; preserve
its first-party Hugging Face repository ID as the canonical checkpoint ID.

## September 9, 2026 audit

[Model documentation](https://dev.meta.ai/docs/models.md) now lists
`muse-spark-1.3`, `muse-image-1.0`, and `muse-voice-transcribe-1.0`.
Spark 1.3 is proprietary, with 1,048,576-token context; its contributor
selector is an alias. Audio is documented as degraded/not fully supported, so
the 1.3 record does not copy 1.2's audio-input capability.

The [image request schema](https://dev.meta.ai/docs/api-reference/images/schemas.md)
allows up to ten images and reasoning-strength selection. Its size parameter
describes aspect ratios rather than fixed pixel dimensions; leave catalog
sizes empty rather than inventing resolutions. The
[speech-to-text guide](https://dev.meta.ai/docs/speech-to-text.md) uses the same
voice model for file and realtime transcription; no duration ceiling or
initial release date is recorded. Image launch date is also left unset.
Glimmer remains the distinct Apache-2.0 open-weight model, not a Spark variant
or a Meta-native API endpoint.

## November 2, 2026 audit

The [model list](https://dev.meta.ai/docs/models.md) documents
`muse-wonder-1.0`: proprietary API preview, 1,048,576 tokens, text/image/audio/video
input, tools, reasoning, and structured output. Wonder Full is a Muse Code mode,
not a verified separate API model. No exact public API launch day or output
ceiling is recorded.

[Muse Spark Open](https://dev.meta.ai/docs/muse-spark-open) and its
[checkpoint list](https://dev.meta.ai/docs/muse-spark-open/get-the-model)
establish the BF16 canonical ID, multimodal inputs, tools, reasoning, and 1M
context. Its [Muse Model License](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B/blob/main/LICENSE.md)
is recorded as `muse-model`, not Apache-2.0 or proprietary. The October 15
checkpoint release is not used as a native API release date. OpenRouter serves
both Wonder and Spark Open; Meta's own API mapping includes only Wonder.

## November 9, 2026 audit

The [Muse Ember API page](https://dev.meta.ai/docs/muse-ember) documents
`muse-ember-1.0`, 1,048,576 context tokens, 524,288 max output tokens, and
text, image, video, and audio input. It supports thinking, tools, and
structured output. No dated native API release was established.

Remove the older Groq Llama 3 8B/70B, Llama 3.2 Vision preview, and Llama Guard 3
records. Remove Groq availability for Llama Guard 4, which is still listed on
OpenRouter. [Groq's deprecation table](https://console.groq.com/docs/deprecations)
gives the shutdown dates and distinguishes the enterprise exception for
Llama 3.1 8B and Llama 3.3 70B.

## December 9, 2026 audit

The [Meta launch](https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1)
dates API availability of `muse-ember-1.1` to December 7. The
[model card](https://dev.meta.ai/docs/muse-ember) confirms the 1.0 modalities,
tools, structured output, thinking, and 1,048,576 / 524,288 token limits.
[OpenRouter](https://openrouter.ai/api/v1/models/meta/muse-ember-1.1:free/endpoints)
serves `meta/muse-ember-1.1:free`. [Vercel](https://vercel.com/changelog/muse-ember-1-1-now-available-on-ai-gateway-for-free)
and [Cloudflare](https://developers.cloudflare.com/ai/models/meta/muse-ember-1.1/)
serve `meta/muse-ember-1.1`. [Google Cloud](https://docs.cloud.google.com/gemini/platform/models/partner-models/meta/muse-ember-1-1)
accepts `muse-ember-1.1` in the global Meta Responses endpoint's model field.
The Google Cloud route lists text and image input. Vercel identifies its
earlier Tinsel Alpha listing as the same model.

## December 16, 2026 audit

[Meta's launch notes](https://research.meta.ai/blog/muse-ember-1-1) announced
free usage through December 15. OpenRouter's
[free endpoint list](https://openrouter.ai/api/v1/models/meta/muse-ember-1.1:free/endpoints)
is empty, and the active [paid model](https://openrouter.ai/meta/muse-ember-1.1)
uses `meta/muse-ember-1.1`. The OpenRouter mapping now uses the paid selector.

## December 17, 2026 audit

[Meta's December 16 launch](https://research.meta.ai/blog/muse-video2-and-image2)
and [media API documentation](https://dev.meta.ai/docs/media-generation)
verify native selectors `muse-image-2.0` and `muse-video-2.0`. The
[image guide](https://dev.meta.ai/docs/muse-image) allows one to ten output
images and flexible sizes. The [video guide](https://dev.meta.ai/docs/muse-video)
documents asynchronous generation with embedded sound.

OpenRouter's [image](https://openrouter.ai/api/v1/models/meta/muse-image-2/endpoints)
and [video](https://openrouter.ai/api/v1/models/meta/muse-video-2/endpoints)
endpoint lists verify `meta/muse-image-2` and `meta/muse-video-2`. The
[Vercel AI Gateway list](https://ai-gateway.vercel.sh/v1/models) uses
`meta/muse-image-2.0` and `meta/muse-video-2.0`.

[Meta's API pricing and availability page](https://dev.meta.ai/docs/pricing-rate-limits)
now lists Standard as the only Model API mode and limits Contributor mode to
Muse Code subscriptions. The two Spark Contributor API aliases were removed.

## December 18, 2026 audit

[Meta's December 17 launch](https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice)
and [API guide](https://dev.meta.ai/docs/muse-realtime-voice) verify
`muse-realtime-voice-1.0` at `wss://api.meta.ai/v1/voice/realtime`. The model
streams audio in and audio with transcripts out, with a 60-minute session
limit. Tool execution and deeper reasoning are delegated to another model or
the caller's agent. [Vercel AI Gateway](https://vercel.com/changelog/muse-realtime-voice-1-0-now-available-on-ai-gateway)
serves `meta/muse-realtime-voice-1.0`.

## December 19, 2026 audit

[Meta's December 18 release](https://research.meta.ai/blog/muse-glimmer-1-5)
and [model documentation](https://dev.meta.ai/docs/muse-glimmer) establish
Muse Glimmer 1.5 with text, image, and video inputs, reasoning, tool calls,
and a 1,048,576-token context. The
[Apache-2.0 weight upload](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/commit/e1a4fc2f5a3efc1f167d4146ce521a2ecf64c48a)
publishes the complete `meta-models/Muse-Glimmer-1.5-30B` checkpoint.
Alternative quantizations serve the same model, and draft checkpoints are
speculative decoding companions.

[OpenRouter](https://openrouter.ai/api/v1/models/meta/muse-glimmer-1.5/endpoints)
serves `meta/muse-glimmer-1.5` via Inworld. [Ollama](https://ollama.com/library/muse-glimmer-1.5)
documents the local `muse-glimmer-1.5` selector with text and images.

[Inworld's model card](https://inworld.ai/models/inworld-models-muse-glimmer-1-5)
also documents the native `inworld/models/muse-glimmer-1.5` serving ID.

## December 20, 2026 audit

The [Vercel AI Gateway release](https://vercel.com/changelog/muse-glimmer-1-5-now-available-on-ai-gateway)
and [model-list API](https://ai-gateway.vercel.sh/v1/models) document
`meta/muse-glimmer-1.5` as a hosted selector.

## December 21, 2026 audit

[Microsoft's December 18 announcement](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/announcing-availability-of-muse-models-from-meta-in-microsoft-foundry/4582214)
and [Foundry partner model catalog](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-from-partners#meta-superintelligence-labs)
establish the public-preview catalog selectors `muse-wonder-1.0`,
`muse-spark-1.3`, and `muse-ember-1.1`. The Foundry deployments take
text and image input and use the name of the deployment at runtime.

## December 28, 2026 audit

[OpenRouter's TEE model page](https://openrouter.ai/meta/muse-glimmer-1.5:tee)
and [endpoint list](https://openrouter.ai/api/v1/models/meta/muse-glimmer-1.5:tee/endpoints)
identify Chutes for `meta/muse-glimmer-1.5:tee`.
The [Chutes live model list](https://llm.chutes.ai/v1/models) serves
the NVFP4 checkpoint as `meta/Muse-Glimmer-1.5-30B-TEE` and advertises
text and image input and a 65,536-token output limit on that route.

## December 29, 2026 audit

The [Stem Fission weight commit](https://huggingface.co/facebook/stem-fission/commit/ae009a93ae9a4eeecc05568b55ce9f13056ca335)
and [reference implementation](https://github.com/facebookresearch/stem-fission)
publish MIT audio-to-audio weights. The local CLI defaults to `v1-Large`
and also accepts `v1-Small` and `dereverb-v1-Large`. The first two
separate four musical stems. The dereverb checkpoint separates isolated
vocals into vocals and reverb.

## December 30, 2026 audit

[Fireworks' December 29 changelog](https://docs.fireworks.ai/updates/changelog)
adds the preview `accounts/fireworks/routers/muse-spark-open-ultrafast`
selector. Its [serverless model page](https://app.fireworks.ai/models/fireworks/muse-spark-open)
also verifies the standard `accounts/fireworks/models/muse-spark-open`
selector for the same checkpoint.
