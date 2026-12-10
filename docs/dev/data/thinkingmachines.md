# Thinking Machines Lab

Official sources:

- Inkling release: https://thinkingmachines.ai/news/introducing-inkling/
- Inkling model card: https://thinkingmachines.ai/model-card/inkling/
- Open weights and deployment guide:
  https://huggingface.co/thinkingmachines/Inkling
- Inkling-Small release:
  https://thinkingmachines.ai/news/inkling-small/
- Inkling-Small weights and model card:
  https://huggingface.co/thinkingmachines/Inkling-Small
- Tinker model IDs and context options:
  https://tinker-docs.thinkingmachines.ai/tinker/models/
- Together AI serverless announcement and API example:
  https://www.together.ai/blog/together-ai-brings-thinking-machines-labs-new-model-inkling-on-day-0

Tinker exposes Inkling as `thinkingmachines/Inkling`. Together AI exposes the
same model as `thinkingmachines/inkling`; keep that spelling difference in the
Together provider mapping rather than as a model alias.

The released model has a 1,048,576-token architectural context limit. Tinker
currently offers 64K and 256K sampling configurations, while Together advertises
the full 1M context window.

Inkling-Small is now released with Apache-2.0 weights and is callable on Tinker
as `thinkingmachines/Inkling-Small`. Its architecture supports a one-million-
token context, while current Tinker sampling configurations are smaller.

## November 12, 2026 audit

[Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small/) launched
on Tinker on November 5. The November 12 update released the
[Apache 2.0 weights](https://huggingface.co/thinkingmachines/Inkling-2-Small).
The [model card](https://thinkingmachines.ai/model-card/inkling-2-small/)
describes text and image input, text output, and a 1M architectural context.
[Tinker](https://tinker-docs.thinkingmachines.ai/tinker/models/) documents the
base model ID and a separate 256K configuration. [Together](https://docs.together.ai/docs/serverless/models)
lists the same case-sensitive model ID with 1,048,576 context and tool use.
[OpenRouter](https://openrouter.ai/api/v1/models) lists its lower-case route.

## November 17, 2026 audit

[Ollama](https://ollama.com/library/inkling-2-small) lists Inkling 2 Small
as `inkling-2-small` for its hosted API and `inkling-2-small:cloud` for
local CLI access to the cloud model.
[Cloudflare Workers AI](https://developers.cloudflare.com/changelog/post/2026-11-12-inkling-2-small-workers-ai/)
uses `@cf/thinkingmachines/inkling-2-small` and requires an account ID in
the REST base URL. [Vercel AI Gateway](https://vercel.com/ai-gateway/models/inkling-2-small)
uses `thinkingmachines/inkling-2-small`.

## November 21, 2026 audit

[Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/) launched on
November 20 with Apache-2.0 open weights. Its
[model card](https://thinkingmachines.ai/model-card/inkling-2-mini/) and
[Hugging Face repository](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
establish text/image input, text output, tool-oriented reasoning, a 1,048,576-
token context, and the `thinkingmachines/Inkling-2-Mini` selector. The release
says it is available on Tinker for inference and customization.

[OpenRouter](https://openrouter.ai/thinkingmachines/inkling-2-mini) serves
`thinkingmachines/inkling-2-mini`, while
[Ollama](https://ollama.com/library/inkling-2-mini) uses `inkling-2-mini` for
local inference. Ollama does not currently label the Mini listing as a cloud
model, so it is not added to Ollama Cloud.

## December 10, 2026 audit

[Together's December 9 changelog](https://docs.together.ai/docs/changelog)
retired serverless `thinkingmachines/Inkling`. Dedicated deployment remains
available. Remove the serverless catalog route and retain the native model.
