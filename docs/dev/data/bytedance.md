# ByteDance Seed

- [Seed-OSS-36B-Instruct model card](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct)
- [Seed-OSS deployment examples](https://github.com/ByteDance-Seed/seed-oss)
- [Company information](https://www.bytedance.com/about?locale=en)

Seed-OSS-36B Instruct is a self-hosted Apache-2.0 checkpoint with a
524,288-token context, a configurable thinking budget, and function calling.
Its weights do not establish that hosted Seed 2 models are open-weight.

## November 12, 2026 audit

[Seedream 5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5)
was announced on November 9. The [Volcano Ark guide](https://console.volcengine.com/ark/region:cn-beijing/docs/seedream-5-5)
documents the callable `doubao-seedream-5-5-261028`, three resolution presets,
and layer decomposition returning up to 100 images including the base image.
Standard generation and editing return one image. The first public API day
is unverified. [BytePlus ModelArk](https://docs.byteplus.com/en/docs/ModelArk/seedream-5-5)
uses `dola-seedream-5-5-261028` on its own endpoint. OpenRouter lists
`bytedance-seed/seedream-5-5`.

## November 17, 2026 audit

[Volcano Ark's release notes](https://console.volcengine.com/ark/region:cn-beijing/docs/model-release-announcement)
list `doubao-seedance-2-5-flash-261115` for video generation, editing, and
extension at 480p and 720p. [BytePlus ModelArk](https://docs.byteplus.com/en/docs/ModelArk/seedance-2-5)
uses `dreamina-seedance-2-5-flash-261115`. [OpenRouter](https://openrouter.ai/bytedance/seedance-2.5-flash)
uses `bytedance/seedance-2.5-flash` on its video API. The snapshot suffix
does not establish the first public API date.

## November 26, 2026 audit

The [Doubao Voice API reference](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-websocket?lang=zh)
documents `doubao-seed-tts-3.0` as the streaming text-to-speech selector.
It belongs to Volcengine's voice API. [OpenRouter](https://openrouter.ai/bytedance-seed/seed-tts-3-0)
lists `bytedance-seed/seed-tts-3-0` as a speech route dated November 25.
The native release date and common model-wide limits are unverified.

## December 3, 2026 audit

[Volcano Ark](https://docs.volcengine.com/docs/ark/seed-audio-1-5?lang=en)
lists `doubao-seed-audio-1-5-261128`. The [BytePlus ModelArk catalog](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/model-list)
uses `dola-seed-audio-1-5-261128` and documents text, image, audio, and video
inputs and audio or dubbed video output, depending on the task.
[OpenRouter](https://openrouter.ai/api/v1/models/bytedance-seed/seed-audio-1-5/endpoints)
serves the model as `bytedance-seed/seed-audio-1-5` through its speech API.

## December 17, 2026 audit

The [Volcano Ark release log](https://console.volcengine.com/ark/region:cn-beijing/docs/model-release-announcement)
and [model list](https://docs.volcengine.com/docs/ark/model-list?lang=en)
verify `doubao-seed-2-2-turbo-261215` with 1,048,576 context and 262,144
output tokens. The [usage guide](https://ark.volcengine.com/region:cn-beijing/docs/coze-seed-2-2-turbo)
also documents the separate `coze-2-2-turbo-261215` selector with the same
limits, and verifies text, image, video, and audio inputs and tool calling.

## December 19, 2026 audit

[Volcano Ark's release log](https://console.volcengine.com/ark/region:cn-beijing/docs/model-release-announcement)
lists `doubao-seedance-2-6-261215`. The [model catalog](https://docs.volcengine.com/docs/ark/model-list?lang=en)
documents 4–30 second clips at 24 fps, up to 4K. The
[BytePlus release log](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/model-release-announcement)
uses `dreamina-seedance-2-6-261215`. [Vercel](https://vercel.com/changelog/seedance-2-6-now-available-on-ai-gateway)
and [OpenRouter](https://openrouter.ai/api/v1/models/bytedance/seedance-2.6/endpoints)
serve `bytedance/seedance-2.6`.

Volcano Ark's [current model catalog](https://console.volcengine.com/ark/region:cn-beijing/docs/model-list)
also verifies the previously missing rolling `doubao-seed-evolving`
selector. The December update adds audio input. Its API card documents
text, image, audio, and video inputs and a 1,048,576-token context with up to
262,144 output tokens.

[Runway's December 18 changelog](https://docs.dev.runwayml.com/changelog/)
lists `seedance2_6` as a separate provider route with multimodal references.

## December 20, 2026 audit

The [BytePlus model card](https://ai.byteplus.com/ark/region:ap-southeast-1/model/detail?Id=dreamina-seedance-2-6-flash)
identifies Seedance 2.6 Flash as `dreamina-seedance-2-6-flash-261215` and
specifies 4–30 second clips at 24 fps in 720p and 1080p. The
[BeatAPI changelog](https://beatapi.io/changelog) and
[request reference](https://docs.beatapi.io/api-reference/video-api/seedance-2-6)
establish the December 19 launch of `seedance-2.6` and `seedance-2.6-flash`
on BeatAPI. The [BytePlus usage guide](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-and-2-6)
and [Volcano Ark usage guide](https://docs.volcengine.com/docs/ark/seedance-2-5-and-2-6?lang=zh)
still describe Flash access as forthcoming, so Flash is mapped to BeatAPI.

## December 22, 2026 audit

[OpenRouter's all-modality model list](https://openrouter.ai/api/v1/models?output_modalities=all)
adds `bytedance/seedance-2.6-flash` for the existing Flash model.

## December 24, 2026 audit

[Vercel AI Gateway](https://vercel.com/ai-gateway/models/bytedance/seedance-2.6-flash) also serves `bytedance/seedance-2.6-flash`.

## December 31, 2026 audit

The December 30 [DreamLite2 upload](https://huggingface.co/ByteDance/DreamLite2/commit/fbe01c45cebcceeae80ceaa59d6ef0a9251ffe83)
publishes both Base and the four-step Mobile model as distinct subdirectories.
The [model card](https://huggingface.co/ByteDance/DreamLite2) documents the
local identifiers, generation and reference-image editing, and CC BY-NC 4.0.
