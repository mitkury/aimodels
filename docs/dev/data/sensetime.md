# SenseTime

- [Company overview](https://www.sensetime.com/en/about-index)
- [SenseNova U1.6 release](https://www.sensetime.com/cn/news/sensenova-u1-6-open-source-20261124-1152)

## November 27, 2026 audit

The [SenseNova U1.6 model card](https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT)
publishes the original sharded Apache 2.0 weights. The
[upstream guide](https://github.com/OpenSenseNova/SenseNova-U1/blob/main/docs/u1.6_model.md)
documents text-to-image generation, editing and native self-correction. The
release announcement lists a separate hosted SenseNova U1.6 Lite API on
SenseNova Token Plan. The public sources checked did not establish its exact
request selector.

## November 28, 2026 audit

The [RoboRSI-27B full release](https://huggingface.co/blog/sensenova/roborsi)
and the [Apache 2.0 checkpoint](https://huggingface.co/sensenova/SenseNova-RoboRSI-27B)
document image and text inputs and native reasoning and tool-call parsing.
The [configuration](https://huggingface.co/sensenova/SenseNova-RoboRSI-27B/blob/main/config.json)
sets 262,144 text positions. The November 27 model-card update links the
[official GGUF builds](https://huggingface.co/sensenova/SenseNova-RoboRSI-27B-GGUF)
of the same checkpoint.

## December 11, 2026 audit

The [SenseNova Realita card](https://huggingface.co/sensenova/SenseNova-Realita-V1.0),
[upstream weight commit](https://huggingface.co/sensenova/SenseNova-Realita-V1.0/commit/b8641ebd2e991523b5a7c7f809a766ee0ba6541d),
and December 10 [inference code release](https://github.com/OpenSenseNova/SenseNova-Realita)
verify the downloadable `sensenova/SenseNova-Realita-V1.0` checkpoint for
streaming audio-video generation from a character image and text or audio.
The card documents 544p and 768p inference and distinguishes the Apache 2.0
runtime from the MiniMax H3 Community License Agreement governing the weights.

## December 15, 2026 audit

[SenseTime's December 14 launch](https://www.sensetime.com/cn/news/sensenova-6-9-flash-launch-20261214-1902)
introduces SenseNova 6.9 Flash. The
[Token Plan model guide](https://token.sensetime.com/docs/guides/llm/overview)
gives `sensenova-6.9-flash` as the native selector.
[Qiniu's model card and request guide](https://www.qiniu.com/ai/model/sensenova/sensenova-6.9-flash)
verify `sensenova/sensenova-6.9-flash` at its OpenAI-compatible API with
text/image input, text output, 1,000,000 context tokens, 393,216 output tokens,
tool calling, reasoning, and structured outputs. The recorded limits come
from Qiniu's documentation.

## December 25, 2026 audit

The [SenseTime announcement](https://www.sensetime.com/en/news/sensenova-decision-4b-open-source-20261224-1515)
and [BF16 model card](https://huggingface.co/sensenova/SenseNova-Decision-4B)
confirm Apache 2.0 weights for a multimodal model that returns structured
decisions, spatial grounding and temporal grounding. The
[December 23 weight commit](https://huggingface.co/sensenova/SenseNova-Decision-4B/commit/efc962e6e6)
contains the checkpoint. The December 24
[Q8](https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8/commits/main)
and [Q4](https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4/commits/main)
releases package it for local inference. SenseTime offers enterprise API
access, but its announcement gives no exact hosted selector.
