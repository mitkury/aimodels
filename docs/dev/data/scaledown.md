# ScaleDown

Official sources:

- [Product catalog](https://scaledown.ai/)
- [Toolcall API reference](https://docs.scaledown.ai/api-reference/toolcall.md)
- [Toolcall guide](https://docs.scaledown.ai/api-reference/toolcall-overview.md)
- [Company profile](https://www.linkedin.com/company/scaledown-ai/)

## December 2, 2026 audit

The native chat-completions endpoint accepts `toolcall` and its pinned
equivalent `toolcall-1`. The documented response contains one native tool call
and leaves message content empty. OpenRouter independently lists
[`scaledown/toolcall:free`](https://openrouter.ai/scaledown/toolcall%3Afree)
with an active ScaleDown endpoint. [Vercel AI Gateway](https://vercel.com/ai-gateway/models/scaledown/toolcall)
serves `scaledown/toolcall`.

## December 16, 2026 audit

OpenRouter's [Toolcall Fast page](https://openrouter.ai/scaledown/toolcall-fast%3Afree)
and [endpoint list](https://openrouter.ai/api/v1/models/scaledown/toolcall-fast:free/endpoints)
verify the separately callable `scaledown/toolcall-fast:free` tier of
Toolcall, capped at 100,000 input tokens. It accepts text and returns one
tool call. Native `toolcall` continues to use its existing mapping.

## December 28, 2026 audit

OpenRouter's [model card](https://openrouter.ai/scaledown/toolcall-fast)
and [live endpoints](https://openrouter.ai/api/v1/models/scaledown/toolcall-fast/endpoints)
verify `scaledown/toolcall-fast` with metered input. The earlier
`scaledown/toolcall-fast:free` is absent from the live list and returns
HTTP 404 in the endpoint lookup. The standard `scaledown/toolcall:free`
still appears in the live listing.
