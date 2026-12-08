# Allen Institute for AI

Official sources:

- [About Ai2](https://allenai.org/about)
- [Molmo 3 launch](https://huggingface.co/blog/allenai/molmo3)
- [MolmoWeb 2 launch](https://allenai.org/blog/molmoweb2)

## December 4, 2026 audit

Ai2 released the Apache 2.0 vision-language checkpoints
[`allenai/Molmo3-4B`](https://huggingface.co/allenai/Molmo3-4B/commit/f33d9241025453efa9beca0b74ac6251e3072aa3)
and [`allenai/Molmo3-8B`](https://huggingface.co/allenai/Molmo3-8B/commit/59c18d0b4f522583e4cb24843424e8c3da500783)
on December 3. The checkpoint configurations set 16,384 text positions.
Both accept text, images and video and support text and spatial grounding
outputs. [Ollama](https://ollama.com/library/molmo3/tags) lists
`molmo3:4b` and `molmo3:8b` for local inference.

Ai2's December 2 MolmoWeb 2 release publishes Apache 2.0 weights for
[`allenai/molmoweb2_4B`](https://huggingface.co/allenai/molmoweb2_4B/commit/f06e9ba182dd45c899e11143271ebd67a607922e),
[`allenai/molmoweb2_9B`](https://huggingface.co/allenai/molmoweb2_9B/commit/5cfd76408481c62de01b133bc6a7ba08183bd1d6),
and [`allenai/molmoweb2_27B`](https://huggingface.co/allenai/molmoweb2_27B/commit/2ba4e1fb12f3a4d0c2caf66901b0ccd06db59c70).
Their configurations set 262,144 text positions. They generate text
representing browser actions from screenshots and instructions. The catalog
lists the final checkpoints.

## December 8, 2026 audit

Ai2's [December 1 launch](https://allenai.org/blog/dr-tulu2) links the final
Apache-2.0 `allenai/DR-Tulu2-4B` checkpoint and its
[first weight commit](https://huggingface.co/allenai/DR-Tulu2-4B/commit/b44cda4a6601b0f024b276b03ca32ebff25f728f).
The [card](https://huggingface.co/allenai/DR-Tulu2-4B) documents text input,
research reasoning and tool calls, and a 128K training context. The catalog
records the documented training context. No hosted selector was verified.
