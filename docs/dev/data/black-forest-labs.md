# Black Forest Labs

Official sources:

- [Company information](https://bfl.ai/careers)
- [FLUX 3.1 Image release](https://bfl.ai/blog/flux-3-1)
- [FLUX 3.1 Image API reference](https://docs.bfl.ml/api-reference/utility/generate-an-image-with-flux-3-1.md)

## December 4, 2026 audit

Black Forest Labs launched FLUX 3.1 Image on December 3. The API endpoint
`POST /v1/flux-3.1-image` takes text and optional reference images and
returns one image. Generation supports standard resolution presets and
custom dimensions. Fast and quality are request modes for the same selector.
[OpenRouter](https://openrouter.ai/black-forest-labs/flux-3-1-image) serves
`black-forest-labs/flux-3-1-image`. [Vercel AI Gateway](https://vercel.com/ai-gateway/models/bfl/flux-3.1-image)
serves `bfl/flux-3.1-image` in quality mode.

## December 10, 2026 audit

The [FLUX 3.1 Video launch](https://bfl.ai/blog/flux-3-1-video) and
[API guide](https://docs.bfl.ml/flux_3_1/flux31_video_overview.md) establish
`POST /v1/flux-3.1-video`. The endpoint takes text and optional image,
video, or audio references and returns one MP4 with synchronized audio.
It supports 5 to 20 seconds and the `hd`, `fhd`, `qhd`, and `uhd` resolution
presets. Fast and quality are modes of the same model. [OpenRouter](https://openrouter.ai/api/v1/models/black-forest-labs/flux-3-1-video/endpoints)
serves `black-forest-labs/flux-3-1-video`, and [Vercel AI Gateway](https://vercel.com/ai-gateway/models/bfl/flux-3.1-video)
serves `bfl/flux-3.1-video`.

## December 24, 2026 audit

The [FLUX Video Upscale API guide](https://bfl.mintlify.app/flux_tools/flux_video_upscale)
identifies `POST /v1/flux-tools/video-upscale-v2` and confirms that the
existing `video-upscale-v1` endpoint now serves V2 with the same request
schema. The model accepts video and optional text and supports 1080p, 2K
and 4K output. The [OpenRouter video model list](https://openrouter.ai/api/v1/models?output_modalities=video)
uses `black-forest-labs/flux-video-upscale`.
