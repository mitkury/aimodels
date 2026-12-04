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
