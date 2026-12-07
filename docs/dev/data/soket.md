# Soket AI

[Soket AI's company page](https://soket.ai/about) records its 2019 founding
and Bengaluru headquarters.

## December 7, 2026 audit

The [EKA-1 release post](https://soket.ai/research/eka_1) links the public
Apache-2.0 [post-trained checkpoint](https://huggingface.co/soketlabs/EKA-1).
The [December 7 repository snapshot](https://huggingface.co/soketlabs/EKA-1/commit/ed07512b51170e3da36fc5ba7bcdfeda06ada126)
contains the safetensors weights, [65,536-token configuration](https://huggingface.co/soketlabs/EKA-1/blob/main/config.json),
and a [chat template](https://huggingface.co/soketlabs/EKA-1/blob/main/chat_template.jinja)
with configurable reasoning and structured tool calls. The card documents
self-hosting under `soketlabs/EKA-1`. No hosted selector or separate output
limit was verified.
