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

## December 9, 2026 audit

Ai2's [December 8 SPECTER3 release](https://allenai.org/blog/specter3) publishes
four Apache-2.0 checkpoints. The cards and weight revisions for
[small](https://huggingface.co/allenai/specter3-small),
[base](https://huggingface.co/allenai/specter3-base),
[large](https://huggingface.co/allenai/specter3-large), and
[late](https://huggingface.co/allenai/specter3-late/commit/ff23489258896bdaedef494b27098261ee87ea00)
establish public weights. The three dense models produce one normalized vector
per text at full dimensions of 640, 1,024, and 2,560 respectively, with tested
32,768-token inputs. Late produces one normalized 128-dimensional vector per
token and takes up to 8,192 tokens. No hosted selector was verified.

## December 18, 2026 audit

Ai2's [December 16 update](https://huggingface.co/blog/allenai/molmoweb2)
announces the 2B variant. The [checkpoint](https://huggingface.co/allenai/molmoweb2_2B/commit/bb4520a4705f4635dea74bb83867a1b0682a6d8c)
provides its final RL weights. [Ollama's model list](https://ollama.com/library/molmoweb2)
lists the local selectors `molmoweb2:2b`, `molmoweb2:4b`, `molmoweb2:9b`,
and `molmoweb2:27b`, each with a 256K context and text and image inputs.
