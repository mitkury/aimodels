# Zyphra

- [Model catalog](https://zyphra.com/models)

## December 11, 2026 audit

The [December 10 release](https://zyphra.com/our-work/zaya1.5-8b-diffusion)
and [Apache 2.0 checkpoint](https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion)
verify `Zyphra/ZAYA1.5-8B-Diffusion` for self-hosted text generation with
a 131,072-token context and native reasoning and tool-call parsing. Its
diffusion draft heads ship with the same checkpoint in the
[upstream weight commit](https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion/commit/2132336e05ca50467de2b760aa4f0755a2c48051).

## December 24, 2026 audit

Zyphra's [model and API guide](https://www.zyphra.com/models/zonos3-small)
documents the December 22 cloud release and the 16K context. The
[live model list](https://api.zyphracloud.com/api/v1/models) returns
`zyphra/ZONOS3-Small`, while the usage examples send `zyphra/zonos3-small`. The [checkpoint card](https://huggingface.co/Zyphra/ZONOS3-Small)
and [tree](https://huggingface.co/Zyphra/ZONOS3-Small/tree/main) establish
Apache 2.0 weights, bidirectional text and audio, structured outputs, and
tool use on compatible runtimes.
