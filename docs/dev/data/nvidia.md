# NVIDIA

Official sources:

- NIM language-model API list:
  https://docs.api.nvidia.com/nim/reference/llm-apis
- Nemotron 3 Ultra model card:
  https://build.nvidia.com/nvidia/nemotron-3-ultra-550b-a55b/modelcard
- Nemotron 3 Super model card:
  https://build.nvidia.com/nvidia/nemotron-3-super-120b-a12b/modelcard
- Nemotron 3 Nano model card:
  https://build.nvidia.com/nvidia/nemotron-3-nano-30b-a3b/modelcard
- Nemotron 3 Nano Omni model card:
  https://build.nvidia.com/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning/modelcard
- Nemotron 3.5 Lightning checkpoint and model card:
  https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- NVIDIA company history:
  https://www.nvidia.com/en-us/about-nvidia/corporate-timeline/

Use the lower-case IDs accepted by NVIDIA's hosted NIM API as canonical IDs.
Downloadable checkpoint names are deployment artifacts and are not aliases
unless the hosted API also accepts them.

Nemotron 3.5 Lightning is published as a 30B-total, 3B-active reasoning model
under OpenMDW-1.1. Use the lower-case hosted ID
`nvidia/nemotron-3.5-lightning-30b-a3b`; map OpenRouter's shorter route rather
than replacing the creator-owned identity with it.

The Nemotron 3 text family documents a 1,048,576-token architectural window but
does not publish a single model-wide maximum output value. Keep `maxOutput`
unknown. Nano Omni documents a 262,144-token context and multimodal input, JSON
output, reasoning, and tool calling.

## November 2, 2026 audit

The [hosted Super VL endpoint](https://build.nvidia.com/nvidia/nemotron-3.5-super-vl-120b-a12b)
establishes the lower-case canonical ID and currently advertises a 262K serving
window. The [full checkpoint](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16)
supports up to 1M architecturally; do not promise that ceiling for the hosted
selector. It has text/image/video input, reasoning and tools under OpenMDW-1.1.

[Bolt 74B A9B 24GB](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB)
and [Dory 1.0 4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16)
are standalone OpenMDW-1.1 checkpoints with 262,144-token windows, reasoning
and tool calling; Bolt also accepts images/video. Keep their exact checkpoint
IDs and exclude them from NVIDIA-native API availability. The Bolt LiLiCorr
repository is only a speculative-decoding companion, not another standalone
chat model. Output ceilings and native API launch dates remain unset.

## November 26, 2026 audit

[Nemotron Labs Image 30B A3B](https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B)
has standalone text-to-image weights in the
[release snapshot](https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B/commit/1bda628830563104bf6bdf53cf0486190251fe5b).
NVIDIA limits the weights to non-commercial research and evaluation.
The catalog lists the card's recommended resolutions. The model accepts
other resolutions and no NVIDIA NIM serving selector was verified.

## December 2, 2026 audit

The [NIM API reference](https://build.nvidia.com/nvidia/nemotron-3_5-rerank-1b/apireference)
and [model card](https://build.nvidia.com/nvidia/nemotron-3_5-rerank-1b/modelcard)
document the hosted preview `nvidia/nemotron-3.5-rerank-1b` with a November 30
release target. It scores text queries against text and image passages, with
a 10,240-token limit per pair in the hosted API. Scores are floats, and the
model generates no output tokens. The reranker uses the NIM Retrieval API
at `ai.api.nvidia.com/v1/retrieval`. NVIDIA publishes
[BF16](https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16) and
[NVFP4](https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-NVFP4) checkpoints
under OpenMDW 1.1. The self-hosted model supports up to 32,768 tokens per pair.

## December 6, 2026 audit

NVIDIA's [Bolt E2B card](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16)
and [December 4 weight upload](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16/commit/fc557a5bc493e2db3bdf0ebb6c81c3330f7fc7b2)
establish the OpenMDW 1.1 checkpoint
`nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16`. The card documents text input
and output, reasoning controls, native tool calling, and published limits
of 64K input and 64K output. Use the card's limits for this checkpoint.
The [2GB GGUF](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB)
is an alternate packaging of the same model. No hosted NIM selector was
verified.

## December 10, 2026 audit

The [December 9 release card](https://huggingface.co/nvidia/Nemotron-Labs-Agent-Context-Aware-Rerank-4B)
and [weight commit](https://huggingface.co/nvidia/Nemotron-Labs-Agent-Context-Aware-Rerank-4B/commit/8794d924d847a23245da36041a7ff9fe5ad62249)
establish the CC BY-NC 4.0 checkpoint `nvidia/Nemotron-Labs-Agent-Context-Aware-Rerank-4B`.
It scores text query and document pairs with a 32,768-token context. The
downloadable weights have no verified NVIDIA NIM selector.

## December 16, 2026 audit

NVIDIA's [NIM API](https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b/apireference)
serves `nvidia/nemotron-3.5-decision-8b` in Preview at `/v1/systemone`.
The [model card](https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b/modelcard)
documents text or JSON state and probabilistic answers, with 131,072 input
tokens per read and zero generated output tokens. The December 15
[BF16 weight commit](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/commit/23d5cfcfa6df559b92b1d4be81c7d980055f829e)
and [NVFP4 weight commit](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4/commit/ef1a265d1bb1cf78685ef48cf249a9e3e0b28535)
publish ungated OpenMDW 1.1 checkpoints.

[DeepInfra](https://deepinfra.com/blog/nvidia-nemotron-3-5-decision-release)
serves `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4` at `/v1/decisions`.
OpenRouter lists active
[`nvidia/nemotron-3.5-decision-8b`](https://openrouter.ai/api/v1/models/nvidia/nemotron-3.5-decision-8b/endpoints)
and [`nvidia/nemotron-3.5-decision-8b:free`](https://openrouter.ai/api/v1/models/nvidia/nemotron-3.5-decision-8b:free/endpoints)
routes.

## December 18, 2026 audit

[Ollama](https://ollama.com/library/nemotron-3.5-decision) documents
`nemotron-3.5-decision:8b` for local inference on the System One endpoint,
with a 128K context and structured decisions from text input.

## December 19, 2026 audit

[NVIDIA's December 18 release](https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/)
and [checkpoint upload](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/commit/6598d93a669a652e2bf48e651adb8e2e45bd227c)
verify `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` under OpenMDW 1.1.
The [model card](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
documents a 1,048,576-token configuration limit, text, tool calling, and
thinking and instruct modes. No NVIDIA NIM selector was verified.

## December 24, 2026 audit

NVIDIA's [Dory2.0 release](https://research.nvidia.com/labs/nemotron/dory2.0/)
and [BF16 model card](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)
document the December 22 open-weight release, 256K context and local tool
calling. The official [NVFP4](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4)
and [GGUF](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF)
repositories contain alternate formats of the same checkpoint.

The [Ollama model page](https://ollama.com/library/nemotron-3.5-super) links
to NVIDIA's existing Nemotron 3.5 Super VL checkpoint. The
[tag list](https://ollama.com/library/nemotron-3.5-super/tags) shows the
December 21 cloud route `nemotron-3.5-super:cloud` and the local default
`nemotron-3.5-super`. Ollama lists 256K for the cloud tag.

## December 25, 2026 audit

[Baseten's December 23 notice](https://www.baseten.co/resources/changelog/model-api-deprecations-for-december-23-2026/)
retires Nemotron 3 Ultra on Model APIs. The
[Nemotron 3.5 Super VL card](https://www.baseten.co/library/nemotron-35-super-vl/)
confirms the replacement `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B`.

## December 28, 2026 audit

OpenRouter's [Nano 30B card](https://openrouter.ai/nvidia/nemotron-3-nano-30b-a3b)
says no provider has served `nvidia/nemotron-3-nano-30b-a3b` since December 22.
Its [live decisions list](https://openrouter.ai/api/v1/models?output_modalities=decisions)
includes paid `nvidia/nemotron-3.5-decision-8b`. Its
[free-tier endpoint lookup](https://openrouter.ai/api/v1/models/nvidia/nemotron-3.5-decision-8b:free/endpoints)
returns HTTP 404.

## January 2, 2027 audit

NVIDIA's [GR00T 2 RoboDojo checkpoint](https://huggingface.co/nvidia/gr00t2-robodojo)
has [five public BF16 shards](https://huggingface.co/nvidia/gr00t2-robodojo/commit/21b0f99380a22ea44eaab7c332621de6773f5787)
under OpenMDW 1.1 for the ARX X5 embodiment. Its output is a robot action
sequence. The catalog has no robot-action output capability, so the
checkpoint is tracked here.
