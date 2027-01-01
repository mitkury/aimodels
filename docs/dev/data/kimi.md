# Kimi

Kimi models and the Moonshot API are maintained by Moonshot AI.

Official sources:

- Model list: https://platform.kimi.ai/docs/models
- Kimi K3 guide: https://platform.kimi.ai/docs/guide/kimi-k3-quickstart
- Models API: https://platform.kimi.ai/docs/api/list-models
- Platform release log: https://platform.kimi.ai/blog/tags/platform

Use release posts to establish model names, dates, and capabilities. Use the API
model list to verify deployable IDs rather than deriving them from product names.

K3 now has [published weights](https://huggingface.co/moonshotai/Kimi-K3)
under the custom [Kimi K3 License](https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE),
recorded as `kimi-k3`. A later variant does not inherit this license without
its own published license evidence.

To list the models available to an API key:

```bash
curl https://api.moonshot.ai/v1/models \
  -H "Authorization: Bearer $MOONSHOT_API_KEY"
```

## November 2, 2026 audit

The [model list](https://platform.kimi.ai/docs/models) and
[K3.1 Pro quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart)
establish `kimi-k3.1-pro`, native image/video input, always-on thinking, strict
JSON schema and tools. The context and maximum output are both 1,048,576;
131,072 is only the default output budget. Preserve the documented
`kimi-k3.1-pro-highspeed` selector as an alias, matching the existing Kimi
highspeed convention. Weights are promised for November 4, so the license
remains proprietary as of this audit. OpenRouter serves the standard route.

## November 4, 2026 audit

The [Chinese model list](https://platform.kimi.com/docs/models) identifies
K2.5 and the K2 preview/thinking variants as already shut down. The
[platform changelog](https://platform.kimi.com/docs/changelog) confirms the
K2 series shutdown in May 2026 and the worldwide K2.5 shutdown in August,
after which K2.5 requests return HTTP 404. Keep those historical records,
but remove native provider availability.

K2.7 Code and K2.6 have a different status: users registered before November
1 can still use them, with full shutdown expected in late December 2026.
Retain their native mappings while documenting that account restriction here.

K3's released weights establish its custom license. K3.1 Pro weights and a
model-specific license could not be verified, so its explicit proprietary
override prevents it inheriting K3's newly recorded license.

## November 9, 2026 audit

Moonshot published [K3.1 Pro weights](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)
under the [Kimi K3.1 Pro License](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE).
Record the custom license separately from K3's license. The highspeed
selector remains an alias.

## December 5, 2026 audit

[Together's December 4 changelog](https://docs.together.ai/docs/changelog)
adds Messages and Responses API support for `moonshotai/Kimi-K3.1-Pro`.
The [serverless catalog](https://docs.together.ai/docs/serverless/models)
also verifies `moonshotai/Kimi-K3`. Map both exact IDs to the existing
Moonshot records.

## December 9, 2026 audit

The [Model Studio release log](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
documents `kimi-k3.1-pro` for Singapore global deployment on December 8.
Map the selector to the existing Kimi K3.1 Pro record.

## December 22, 2026 audit

[Kimi Code's model table](https://www.kimi.com/code/docs/en/kimi-code/models.html)
and [third-party setup guide](https://www.kimi.com/code/docs/en/third-party-tools/claude-code.html)
document the subscription API selector `k3.2-flash`, with image and video
input, 1,048,576 context tokens, and configurable reasoning. The
[launch announcement](https://www.kimi.com/en/blog/kimi-k3-2-flash)
schedules general Moonshot API access and the weight release separately.

## December 26, 2026 audit

[OpenRouter's live endpoint list](https://openrouter.ai/api/v1/models/moonshotai/kimi-k3.2-flash/endpoints)
and the [Vercel AI Gateway catalog](https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-ai-gateway)
verify `moonshotai/kimi-k3.2-flash` for the existing `k3.2-flash` record.
The [Moonshot model list](https://platform.kimi.ai/docs/models) still limits
the model to Kimi Code on the creator's platform.

## December 28, 2026 audit

The [current Moonshot model list](https://platform.kimi.ai/docs/models)
and [K3.2 Flash quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart)
document the pay-as-you-go selector `kimi-k3.2-flash` at
`api.moonshot.ai/v1`, with the usual funded-account requirement.
The guide links strict JSON Schema support and states that
`max_completion_tokens` defaults to 131,072 and can be set to 1,048,576.
The shared context is 1,048,576 tokens. Kimi Code uses `k3.2-flash`.

## December 30, 2026 audit

[Fireworks' December 28 Ultra-fast launch notes](https://forum.fireworks.ai/t/new-models-on-the-fireworks-ai-ultra-fast-tier/175)
document `accounts/fireworks/routers/kimi-k3p1-pro-ultrafast` on the
Fireworks serverless API in preview.

## December 31, 2026 audit

The [December 30 Fireworks launch](https://fireworks.ai/blog/kimi-k3-2-flash-fireworks)
documents standard `accounts/fireworks/models/kimi-k3p2-flash`. The
[December 31 changelog](https://docs.fireworks.ai/updates/changelog) lists
`accounts/fireworks/routers/kimi-k3p2-flash-flex`,
`accounts/fireworks/routers/kimi-k3p2-flash-spot` and
`accounts/fireworks/routers/kimi-k3p1-pro-flex`. Fireworks also documents
[standard K3.1 Pro](https://fireworks.ai/models/fireworks/kimi-k3p1-pro)
as `accounts/fireworks/models/kimi-k3p1-pro`.

## January 1, 2027 audit

Amazon Bedrock added Kimi K3.2 Flash on December 30. Its [model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3-2-flash.html)
documents the US profile `us.moonshotai.kimi-k3.2-flash` and the global
profile `global.moonshotai.kimi-k3.2-flash`. Both work from `us-east-1`.
The separate global provider entry lets callers explicitly select the global
profile. AWS lists the unprefixed ID as the underlying model identifier and
marks in-Region invocation as unsupported.
