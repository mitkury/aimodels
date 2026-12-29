# Z.ai

Official sources:

- GLM-5.2 guide: https://docs.z.ai/guides/llm/glm-5.2
- GLM-5.1 guide: https://docs.z.ai/guides/llm/glm-5.1
- GLM-5V-Turbo guide: https://docs.z.ai/guides/vlm/glm-5v-turbo
- Release notes: https://docs.z.ai/release-notes/new-released
- Chat Completions API:
  https://docs.z.ai/api-reference/llm/chat-completion
- GLM-5.2 weights and license: https://huggingface.co/zai-org/GLM-5.2
- GLM-5.1 weights and license: https://huggingface.co/zai-org/GLM-5.1
- Company history: https://www.zhipuai.cn/en/about

The callable Z.ai API IDs are canonical. The Hugging Face organization uses
checkpoint IDs such as `zai-org/GLM-5.2`; those are deployment identifiers, not
aliases for the hosted API.

GLM-5.2 and GLM-5.1 weights are MIT licensed. GLM-5V-Turbo is recorded as
proprietary until Z.ai publishes an equivalent weight license for that model.

## September 9, 2026 audit

[GLM-5.3](https://docs.z.ai/guides/llm/glm-5.3) and
[GLM-5.3 Flash](https://docs.z.ai/guides/llm/glm-5.3-flash) document
one-million-token context, 128,000-token output, thinking, tools, and structured
output. Flash additionally accepts images and video; do not assign those
capabilities to the text-only flagship.
[Release notes](https://docs.z.ai/release-notes/new-released) establish
August 18 and August 26 respectively.

The [5.3 model card](https://huggingface.co/zai-org/GLM-5.3) uses the custom
`glm-5.3` license, while [Flash](https://huggingface.co/zai-org/GLM-5.3-Flash)
uses MIT. These must not inherit the same license.

## November 2, 2026 audit

The [GLM-5.3 Flash guide](https://docs.z.ai/guides/llm/glm-5.3-flash)
documents `glm-5.3-flashx` as the faster separately selectable API variant,
sharing Flash's capabilities, limits and license. OpenRouter confirms
`z-ai/glm-5.3-flashx`. Do not create models for third-party Prime serving
routes or infer a release date from their listing dates.

## November 4, 2026 audit

The [current Flash guide](https://docs.z.ai/guides/vlm/glm-5.3-flash)
now explicitly lists the callable `glm-5.3-flashx-legal` model code and
describes its legal-domain training. Add a separate record with the guide's
shared modalities, context, thinking and tools. No model-specific published
weight license or API release date was verified; keep a proprietary license
override instead of assuming the base Flash weights' MIT license.

## December 2, 2026 audit

The [GLM-5.4 guide](https://docs.z.ai/guides/llm/glm-5.4) lists the public
`glm-5.4` API selector, text/image/video input, reasoning, tools, structured
outputs, 1M context and 128K output. [API pricing](https://docs.z.ai/guides/overview/pricing)
now lists GLM-5.4. The model's public weight release and license remain
unverified.

[OpenRouter](https://openrouter.ai/api/v1/models/z-ai/glm-5.4/endpoints) serves
`z-ai/glm-5.4`, [Vercel AI Gateway](https://vercel.com/changelog/glm-5-4-now-available-on-ai-gateway)
serves `zai/glm-5.4`, and [Baseten](https://www.baseten.co/resources/changelog/glm-54-available-on-baseten/)
serves `zai-org/GLM-5.4`. The catalog uses Z.ai's documented native limits.

## December 3, 2026 audit

[BytePlus ModelArk's model catalog](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/model-list)
lists GLM-5.4 as `glm-5-4-261123`, with a 1M-class context, vision inputs,
and function calling. Map it to the existing `glm-5.4` model.

## December 6, 2026 audit

[Amazon Bedrock's GLM 5.4 card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-zai-glm-5-4.html)
dates its launch to December 4. Bedrock Runtime requires
`us.zai.glm-5.4` or `global.zai.glm-5.4` for cross-Region inference.
Map the US profile to the existing `glm-5.4` record for the catalog's
US East endpoint.

## December 7, 2026 audit

[Ollama's GLM-5.4 listing](https://ollama.com/library/glm-5.4) documents
`glm-5.4` on the hosted chat API. The `glm-5.4:cloud` spelling is used by the
local CLI to forward requests to Ollama Cloud.

## December 8, 2026 audit

The [Alibaba Model Studio release log](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
and [model card](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/glm-5-4)
verify the previously missing `glm-5.4` selector. Model Studio documents
text and image input and a 128K maximum output for its route.

## December 24, 2026 audit

Z.ai published the [MXFP8](https://huggingface.co/zai-org/GLM-5.4/tree/main)
and [BF16](https://huggingface.co/zai-org/GLM-5.4-BF16/tree/main) weights
on December 23. The [MXFP8 history](https://huggingface.co/zai-org/GLM-5.4/commits/main)
records the weight upload and a same-day update to the
[GLM-5.4 License](https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE).
The checkpoints back the existing `glm-5.4` record.

The [Hugging Face inference mapping](https://huggingface.co/api/models/zai-org/GLM-5.4?expand=inferenceProviderMapping) lists live conversational backends for `zai-org/GLM-5.4`.

## December 25, 2026 audit

The [Fireworks December 22 changelog](https://docs.fireworks.ai/updates/changelog#2026-12-22)
verifies the preview selector `accounts/fireworks/routers/glm-5p3-flash-ultrafast`
for a faster serving tier of GLM-5.3 Flash. The
[Baseten December 23 shutdown notice](https://www.baseten.co/resources/changelog/model-api-deprecations-for-december-23-2026/)
retires GLM-5.2 Fast and directs callers to `zai-org/GLM-5.3-Fast`.

## December 29, 2026 audit

The [Fireworks December 28 changelog](https://docs.fireworks.ai/updates/changelog#2026-12-28)
documents the Spot selector `accounts/fireworks/routers/glm-5p4-spot`.
It also confirms the standard selector `accounts/fireworks/models/glm-5p4`,
which accepts a separate `service_tier: "spot"` request option.
