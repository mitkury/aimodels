# Amazon Web Services

Official sources:

- Amazon Nova 2 overview:
  https://docs.aws.amazon.com/nova/latest/nova2-userguide/what-is-nova-2.html
- Nova 2 Lite model card:
  https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-lite.html
- Nova 2 Sonic model card:
  https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-sonic.html
- Nova 2 inference IDs:
  https://docs.aws.amazon.com/nova/latest/nova2-userguide/core-inference.html
- Nova 2 tool use:
  https://docs.aws.amazon.com/nova/latest/nova2-userguide/using-tools.html

Amazon develops Nova and exposes it through Amazon Bedrock. The direct
Bedrock model IDs are canonical; geographic and global inference profile IDs
are routing identifiers, not model aliases.

Nova Multimodal Embeddings uses the direct Bedrock ID
`amazon.nova-2-multimodal-embeddings-v1:0`. Its
[request schema](https://docs.aws.amazon.com/nova/latest/userguide/embeddings-schema.html)
establishes 3,072 default dimensions (256, 384, and 1,024 are also supported),
with text, image, audio, and video inputs. The
[Bedrock card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-amazon-nova-multimodal-embeddings.html)
establishes an October 28, 2025 launch and active availability. This older
omission was added on November 4, 2026 after verifying the missing dimensions.
The service card and request schema describe text limits with different units,
and asynchronous segmentation accepts larger media, so no single context
ceiling or normalization guarantee is recorded.

## November 2, 2026 audit

The [Nova 2.5 Sonic model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html)
establishes the exact ID `amazon.nova-2-5-sonic` (no guessed version suffix),
October 5 launch, 256K context, 64K output, text/speech input and output, and
tool use. It uses InvokeModelWithBidirectionalStream, not Converse or Chat
Completions. Catalog availability does not imply every wrapper adapter supports
that speech protocol.

## December 2, 2026 audit

The [Ergo 1.0 Bedrock card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
establishes a December 1 launch, text input and output, tool calling,
structured outputs, reasoning, and a 131,072-token output limit. The
[weight card](https://huggingface.co/Amazon-FMR/Ergo) documents 1,048,576
context tokens and the Amazon Ergo Open-Weights License. The
[release commit](https://huggingface.co/Amazon-FMR/Ergo/commit/5700ec7df58ec686f71aff5705e640c03aa530f9)
identifies the initial release.

Bedrock documents `amazon.ergo-1.0` as the base model ID and requires a
cross-Region profile. Use `us.amazon.ergo-1.0` for the catalog's US East
endpoint. AWS also supports `global.amazon.ergo-1.0`.
[OpenRouter](https://openrouter.ai/api/v1/models/amazon/ergo-1.0/endpoints)
and [Vercel AI Gateway](https://vercel.com/changelog/ergo-1-0-now-available-on-ai-gateway)
each serve `amazon/ergo-1.0`.

## December 4, 2026 audit

The [Bedrock reranking catalog](https://docs.aws.amazon.com/bedrock/latest/userguide/rerank-supported.html)
lists `amazon.rerank-v1:0` in Oregon and other regions. It uses the
Bedrock Agent Runtime Rerank operation. OpenRouter's
[reranking list](https://openrouter.ai/api/v1/models?output_modalities=rerank)
and [endpoint API](https://openrouter.ai/api/v1/models/amazon/rerank-v1/endpoints)
confirm `amazon/rerank-v1` as a new OpenRouter route for the existing model.

## December 6, 2026 audit

[Amazon Science announced Chronos-3](https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language)
on December 4. Its [Hugging Face model card](https://huggingface.co/amazon/chronos-3-base)
links five forecasting checkpoints. The model accepts numeric time
series with optional text and returns numeric forecasts. The current
catalog schema has no time-series input or output capability.

## December 7, 2026 audit

[Ollama's Ergo listing](https://ollama.com/library/ergo) and the
[Cloud model list](https://ollama.com/api/tags) verify `ergo` on the hosted
chat API. Map it to the existing Amazon Ergo 1.0 record.

## December 8, 2026 audit

The [Databricks release notes](https://docs.databricks.com/aws/en/release-notes/product/2026/december#amazon-ergo-10-is-now-available-on-unity-gateway)
verify the December 4 Unity Gateway route `system.ai.amazon-ergo-1-0` for
the existing model. The gateway uses a workspace-specific endpoint. The
[Databricks company page](https://www.databricks.com/company/about-us) dates
its founding to 2013 in the US.

## December 31, 2026 audit

The [December 29 Runware launch](https://runware.ai/docs/changelog/models/2026)
documents `amazon:ergo@0` on its Chat Completions API with a million-token
context and text I/O.
