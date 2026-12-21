# Shanghai Innovation Institute (OpenMOSS)

- [OpenMOSS organization](https://huggingface.co/OpenMOSS-Team)
- [Institute history](https://english.shanghai.gov.cn/en-IndustrialInnovation-Scitechcenter/20250916/4d6fd38abb7a4ebeaadda4aeac20da8b.html)

## December 13, 2026 audit

The [OpenETA project](https://openmoss.ai/OpenETA/),
[model card](https://huggingface.co/OpenMOSS-Team/ETA0-27B), and
[December 12 weight commit](https://huggingface.co/OpenMOSS-Team/ETA0-27B/commit/d0a12e055c8e58265d79c9c944f2cd995fdcb0b5)
establish `OpenMOSS-Team/ETA0-27B` as an Apache 2.0 Qwen3.8-27B-derived
embodied-agent checkpoint. It accepts text and camera images and produces
text and tool calls. The configuration sets 262,144 text positions, and
the checkpoint's chat template exposes a thinking mode. The catalog
records the full BF16 checkpoint. Draft and quantized files support
deployment of the same model family.

## December 21, 2026 audit

[Nex-AGI](https://nex.sii.edu.cn/n1/en/) is a collaboration initiated by
the institute. The [Nex-IC](https://huggingface.co/nex-agi/Nex-IC) and
[Nex-IC-Flash](https://huggingface.co/nex-agi/Nex-IC-Flash) cards document
text and image input, text output, configurable reasoning, tool calling,
and a 262,144-token context. Their published weight uploads carry the
[MIT](https://huggingface.co/nex-agi/Nex-IC/commit/22c781909ed5a418850b33b477dbbc54c257c0c8)
and [Qwen Community 1.0](https://huggingface.co/nex-agi/Nex-IC-Flash/blob/main/LICENSE)
licenses, respectively.

The [OpenRouter endpoint list](https://openrouter.ai/api/v1/models/nex-agi/nex-ic/endpoints)
returns an active route for `nex-agi/nex-ic`. The Flash checkpoint is
documented for self-hosted use.
