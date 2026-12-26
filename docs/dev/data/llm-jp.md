# LLM-jp

The [LLM-jp project](https://llm-jp.nii.ac.jp/en/) at Japan's National
Institute of Informatics began in 2023.

The [LLM-jp 4.2 8B Thinking card](https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking)
documents Apache-2.0 Japanese/English reasoning weights and a 65,536-token
context. The [weight commit](https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking/commit/85469e585fc2ed84885a7253a2298c6fe2f0eb77)
contains the checkpoint. The creator also publishes
[FP8](https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking-FP8) and
[GGUF](https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking-GGUF) exports.

The [LLM-jp-Live-v1 card](https://huggingface.co/llm-jp/llm-jp-live-v1)
and [inference code](https://github.com/llm-jp/llm-jp-live-v1) document
a Japanese full-duplex model that takes speech and produces text and speech.
The [December 24 checkpoint](https://huggingface.co/llm-jp/llm-jp-live-v1/commit/a9393a759700855e1a044b8b006873adfcfdc029)
includes the trained BF16 components under Apache-2.0. The inference code
downloads the unchanged base model, speech encoder, and codec separately.
