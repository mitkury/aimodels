# LangChain

The [December 16 release](https://www.langchain.com/blog/raven-1-evaluating-agent-trajectories)
introduces Raven 1 for evaluating agent trajectories. It returns typed
decisions from textual trajectories. OpenRouter's [endpoint list](https://openrouter.ai/api/v1/models/langchain/raven-1:free/endpoints)
verifies `langchain/raven-1:free` with a 5,000,000-token context. The
[company history](https://www.langchain.com/about) dates LangChain to 2023.

## December 19, 2026 audit

[Vercel AI Gateway](https://vercel.com/changelog/raven-1-now-available-on-ai-gateway)
also serves `langchain/raven-1` on its evaluation API, with free usage
through December 31. The selector is present in the
[Gateway model list](https://ai-gateway.vercel.sh/v1/models).

## January 1, 2027 audit

OpenRouter's [live decisions list](https://openrouter.ai/api/v1/models?output_modalities=decisions)
and [endpoint list](https://openrouter.ai/api/v1/models/langchain/raven-1/endpoints)
confirm an active paid endpoint for `langchain/raven-1`. The [former free endpoint
lookup](https://openrouter.ai/api/v1/models/langchain/raven-1:free/endpoints)
returned HTTP 404, and the free selector was absent from the decisions list.
