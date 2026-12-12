# Cloudflare

- [Company history](https://www.cloudflare.com/our-story/)
- [Workers AI model catalog](https://developers.cloudflare.com/workers-ai/models/)

## December 12, 2026 audit

Cloudflare's [December 11 release](https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/)
and [Workers AI model card](https://developers.cloudflare.com/workers-ai/models/clef-2/)
establish `@cf/cloudflare/clef-2`. It accepts text or structured state and
up to 32 images, with a 65,536-token context. Its output is probabilities
for the options defined by a decision schema. The Apache 2.0
[checkpoint](https://huggingface.co/Cloudflare/clef-2) has a December 11
[weight commit](https://huggingface.co/Cloudflare/clef-2/commit/0fe0dd34811ce7402715d7f37ea48ae3147394df).
The [OpenRouter endpoint list](https://openrouter.ai/api/v1/models/cloudflare/clef-2/endpoints)
confirms `cloudflare/clef-2` on the Decisions API.
