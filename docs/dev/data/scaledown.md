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
