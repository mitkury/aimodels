# DeepSeek

Official sources:

- Models and pricing: https://api-docs.deepseek.com/quick_start/pricing/
- Models API: https://api-docs.deepseek.com/api/list-models/
- Change log: https://api-docs.deepseek.com/updates/

The model-list endpoint is the authority for IDs currently accepted by the
DeepSeek API. Release notes and model pages establish lineage and intrinsic
metadata.

To list the models available to an API key:

```bash
curl https://api.deepseek.com/models \
  -H "Authorization: Bearer $DEEPSEEK_API_KEY"
```

## September 9, 2026 audit

The [August 21 update](https://api-docs.deepseek.com/updates/) introduces
`deepseek-v4-flash-vision-exp`. The
[model table](https://api-docs.deepseek.com/quick_start/pricing/) documents
image input, one-million-token context, 384,000-token output, thinking,
function calls, and JSON output. Do not infer an open-weight license from
other DeepSeek V4 checkpoints; this experimental API record is proprietary.
OpenRouter and Tencent availability are separately verified in provider
sources.

## September 16, 2026 audit

The [September 10 release](https://api-docs.deepseek.com/updates/) and
[current model table](https://api-docs.deepseek.com/quick_start/pricing/)
identify `deepseek-flash` as the exact native API selector for DeepSeek V4.1
Flash, with vision, thinking, JSON output, and function calling.
The [first-party checkpoint](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
publishes MIT weights; its
[configuration](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/config.json)
sets `max_position_embeddings` to 1,048,576. The
[Chat Completions reference](https://api-docs.deepseek.com/api/create-chat-completion)
explicitly expands the 384K output ceiling to 393,216 tokens; use that exact
value rather than copying older catalog records' decimal interpretation.

DeepSeek has retired V4 Flash and V4 Flash Vision Exp on its own API. Their
legacy IDs temporarily route to V4.1 Flash, not the historical checkpoints.
Keep the historical canonical records and independently listed third-party
availability, but exclude them from DeepSeek-native availability. Do not turn
historical canonical IDs into colliding global aliases or silently change
their identity. The catalog does not currently express provider-local redirect
aliases. Use `deepseek-flash` for new DeepSeek requests.

OpenRouter separately lists `deepseek/deepseek-v4.1-flash`; map it explicitly.
Its advertised output ceiling is 384,000, unlike the native API's 393,216.
The schema has no provider-specific context override, so the intrinsic record
retains the native limit and consumers must account for the provider's limit.

## November 4, 2026 audit

The [API reference](https://api-docs.deepseek.com/api/create-chat-completion/)
now lists only `deepseek-flash` and `deepseek-v4-pro`. The
[April 24 retirement notice](https://api-docs.deepseek.com/updates/)
scheduled `deepseek-chat` and `deepseek-reasoner` for removal on July 24;
remove those historical V3.2 selectors from native availability as well.
The October 17 Flash update keeps `deepseek-flash` as its callable selector;
do not introduce a native `deepseek-v4.1-flash-1017` record from another
provider's revision route.

The published [V4 Pro](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro)
and [V4 Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash) cards both
declare MIT. Update Pro's license and let Flash inherit it; this does not
establish an open-weight license for the separate vision experiment.

## November 9, 2026 audit

The [October 17 update](https://api-docs.deepseek.com/updates/#deepseek-v41-flash-1017-update)
confirms that `deepseek-flash` now serves the 1017 revision. Keep that stable
native selector. Record the separate [MIT checkpoint](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
so OpenRouter and Mistral can resolve their explicitly versioned routes without
overwriting the older OpenRouter Flash route. The providers document their own
output ceilings.

## November 28, 2026 audit

[DeepSeek's August 13 update](https://api-docs.deepseek.com/updates/#deepseek-v4-pro-update)
retains the native `deepseek-v4-pro` selector. The separate
[MIT checkpoint](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)
represents that August revision. Its [configuration](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813/blob/main/config.json)
sets a 1,048,576-token context. [Model Studio's API reference](https://www.alibabacloud.com/help/en/model-studio/deepseek-api)
documents the 393,216-token combined thinking and output ceiling for the
revision and its `deepseek-v4-pro-0813` selector. Model Studio uses
workspace-specific endpoints. [LLM Gateway](https://llmgateway.io/models/deepseek-v4-pro-0813)
also lists the revision under that selector as of November 27.

[OpenRouter's model list](https://openrouter.ai/api/v1/models) lists both
`deepseek/deepseek-v4-pro` and `deepseek/deepseek-v4-pro-0813`. [Together's changelog](https://docs.together.ai/docs/changelog)
lists `deepseek-ai/DeepSeek-V4-Pro-0813` as the serverless replacement for its
original Pro route. The [current Together catalog](https://docs.together.ai/docs/serverless/models)
also lists `deepseek-ai/DeepSeek-V4.1-Flash-1017` and its `-fast` serving
tier. Together confirms the two use the same weights and different selectors.

## December 4, 2026 audit

[LLM Gateway](https://llmgateway.io/models/deepseek-v4.1-flash-1017-ultrafast)
and its [model-list API](https://api.llmgateway.io/v1/models) identify
`deepseek-v4.1-flash-1017-ultrafast` as a Fireworks-hosted serving tier for
the existing DeepSeek V4.1 Flash 1017 model. Map it to the existing Fast
record. The same API lists `deepseek-v4.1-flash-1017` as the standard route.

## December 10, 2026 audit

[Together's December 9 changelog](https://docs.together.ai/docs/changelog)
retired serverless `deepseek-ai/DeepSeek-V4-Pro-0813`. Dedicated deployment
remains available. Remove the serverless catalog route and retain the model.

## December 11, 2026 audit

[Together's December 10 changelog](https://docs.together.ai/docs/changelog)
lists `deepseek-ai/DeepSeek-V4.1-Flash-1017-spot` as a distinct serverless
selector for the 1017 checkpoint in NVFP4. Together documents a 1,000,000-token
context, function calling, structured outputs, and per-million-token rates of
$0.20 input, $0.80 output, and $0.004 cached input. The
[serverless catalog](https://docs.together.ai/docs/serverless/models)
lists this route under chat models.

## December 14, 2026 audit

[DeepSeek's changelog](https://api-docs.deepseek.com/updates/#deepseek-v41-flash-1214-update)
confirms `deepseek-flash` now serves the 1214 revision with the same API
selector and pricing. The [official release commit](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/commit/8108c1f477ea07125394e8be834696f6f9b13cfe)
publishes the MIT checkpoint. The
[configuration](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/8108c1f477ea07125394e8be834696f6f9b13cfe/config.json)
specifies a 1,048,576-token context.
[OpenRouter's endpoint list](https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash-1214/endpoints)
confirms the distinct `deepseek/deepseek-v4.1-flash-1214` selector and a
393,216-token output ceiling on the DeepSeek-backed endpoint.

Ollama publishes a local
[`deepseek-v4.1-flash:763b-a16b-1017-mxfp8` MLX tag](https://ollama.com/library/deepseek-v4.1-flash:763b-a16b-1017-mxfp8)
whose manifest identifies the 1017 checkpoint. For that same revision, the
[Ollama Cloud examples](https://ollama.com/library/deepseek-v4.1-flash:1017-cloud)
send `deepseek-v4.1-flash:1017` to the hosted API.

## December 15, 2026 serving audit

The existing 1214 checkpoint is available through these routes:

| Provider | Exact selector and source |
| --- | --- |
| Alibaba Cloud Model Studio | [`deepseek-v4.1-flash-1214`](https://www.alibabacloud.com/help/en/model-studio/deepseek-api) |
| Cloudflare Workers AI | [`@cf/deepseek-ai/deepseek-v4.1-flash-1214`](https://developers.cloudflare.com/changelog/post/2026-12-14-deepseek-v4.1-flash-1214-workers-ai/) |
| DeepInfra | [`deepseek-ai/DeepSeek-V4.1-Flash-1214`](https://deepinfra.com/deepseek-ai/DeepSeek-V4.1-Flash-1214/api) |
| Fireworks AI | [`accounts/fireworks/models/deepseek-v4p1-flash-1214`](https://fireworks.ai/models/deepseek-ai/deepseek-v4p1-flash-1214) |
| Hugging Face Inference Providers | [`deepseek-ai/DeepSeek-V4.1-Flash-1214`](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V4.1-Flash-1214?expand=inferenceProviderMapping) |
| LLM Gateway | [`deepseek-v4.1-flash-1214`](https://llmgateway.io/models/deepseek-v4.1-flash-1214) |
| MiniMax | [`DeepSeek-Flash`](https://platform.minimax.io/docs/api-reference/text-openai-api) |
| Novita AI | [`deepseek/deepseek-v4.1-flash-1214`](https://blogs.novita.ai/deepseek-v4-1-flash-1214-on-novita-ai/) |
| Ollama local | [`deepseek-v4.1-flash:763b-a16b-1214-mxfp8`](https://ollama.com/library/deepseek-v4.1-flash:763b-a16b-1214-mxfp8) |
| Ollama Cloud API | [`deepseek-v4.1-flash:1214`](https://ollama.com/library/deepseek-v4.1-flash:1214-cloud) |
| OpenRouter Batches | [`deepseek/deepseek-v4.1-flash-1214:batch`](https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash-1214:batch/endpoints) |
| Vercel AI Gateway | [`deepseek/deepseek-v4.1-flash-1214`](https://vercel.com/changelog/deepseek-v4-1-flash-1214-now-available-on-ai-gateway) |

Model Studio still documents the separate `deepseek-v4.1-flash-1017` route.
Cloudflare schedules its 1017 selector to redirect to 1214 on December 28.
For Hugging Face, the [chat routing guide](https://huggingface.co/docs/inference-providers/routing)
uses the repository ID with an optional provider suffix. The OpenRouter
batch entry extends the same checkpoint; its endpoint has its own limits.

## December 16, 2026 audit

The December 15 [Together changelog](https://docs.together.ai/docs/changelog)
and [Baseten changelog](https://www.baseten.co/resources/changelog/deepseek-v41-flash-1214-available-on-baseten/)
both confirm the exact serverless selector
`deepseek-ai/DeepSeek-V4.1-Flash-1214`. Together lists FP4 and
1,000,000 context tokens. Baseten documents image input and four reasoning
effort settings.

## December 18, 2026 audit

Together's [December 17 changelog](https://docs.together.ai/docs/changelog)
announces `deepseek-ai/DeepSeek-V4.1-Flash-1214-fast`, a distinct NVFP4
serverless tier with a 1,000,000-token context. Its [serverless catalog](https://docs.together.ai/docs/serverless/models)
also lists `deepseek-ai/DeepSeek-V4.1-Flash-1214-spot` as a separate chat route
with a 1,048,576-token context. The base 1214 route remains listed.

## December 19, 2026 audit

The [Volcano Ark catalog](https://docs.volcengine.com/docs/ark/model-list?lang=en)
and [BytePlus ModelArk catalog](https://docs.byteplus.com/en/docs/modelark/model-list)
list `deepseek-v4-1-flash-261214` and
`deepseek-v4-1-flash-economy-261214`. The
[BytePlus release notes](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/model-release-announcement)
identify the two routes as using the same checkpoint with separate capacity
and pricing. The economy selector extends the existing 1214 record.

## December 22, 2026 audit

[Vercel's Ultrafast model card](https://vercel.com/ai-gateway/models/deepseek/deepseek-v4.1-flash-1214-ultrafast)
lists `deepseek/deepseek-v4.1-flash-1214-ultrafast` as a separate
accelerated serving route for the existing 1214 checkpoint.

[Fireworks' serverless tier table](https://docs.fireworks.ai/guides/spot-serverless)
also verifies its distinct `accounts/fireworks/routers/deepseek-v4p1-flash-1214-spot`
selector.

## December 24, 2026 audit

[Databricks Unity Gateway](https://docs.databricks.com/aws/en/machine-learning/foundation-model-apis/supported-models)
lists the 1214 snapshot and fast route under `system.ai.deepseek-v4-1-flash-1214`
and `system.ai.deepseek-v4-1-flash-1214-fast`. Its
[December 22 notice](https://docs.databricks.com/aws/en/release-notes/product/2026/december)
schedules retirement for the 1017 fast route on January 22 and the 1017
standard route on February 19, 2027.

## December 25, 2026 audit

[Baseten's December 23 shutdown notice](https://www.baseten.co/resources/changelog/model-api-deprecations-for-december-23-2026/)
confirms that its original DeepSeek V4.1 Flash, V4.1 Flash Fast, and V4
Flash 0731 selectors are retired. The [1017](https://www.baseten.co/library/deepseek-v41-flash-1017/)
and [1017 Fast](https://www.baseten.co/library/deepseek-v41-flash-1017-fast)
cards document their active replacements.

## December 30, 2026 audit

[Fireworks' December 28 Ultra-fast launch notes](https://forum.fireworks.ai/t/new-models-on-the-fireworks-ai-ultra-fast-tier/175)
document `accounts/fireworks/routers/deepseek-v4p1-flash-1017-ultrafast`
as generally available and
`accounts/fireworks/routers/deepseek-v4p1-flash-1214-ultrafast` as preview.
Both are dedicated serving routes for the existing checkpoints.
