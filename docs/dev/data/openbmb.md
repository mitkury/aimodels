# OpenBMB

- [OpenBMB project](https://github.com/OpenBMB)
- [MiniCPM5-2B model card](https://huggingface.co/openbmb/MiniCPM5-2B)
- [Official Ollama listing](https://ollama.com/openbmb/minicpm5-2b)

MiniCPM5-2B is a compact Apache-2.0 checkpoint with a 131,072-token context,
configurable thinking, and tool calling. Map its Ollama registry name at the
provider boundary. No public API release date is recorded.

## December 5, 2026 audit

The [upstream release log](https://github.com/OpenBMB/MiniCPM) dates
MiniCPM5-15B-A2.5B to December 3. The
[Apache 2.0 checkpoint](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)
and [weight upload](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/commit/fdfe38d99b44292618ed29eeef1ec0717dda0a9f)
establish the final weights. The card documents text input and output,
tool calling, hybrid thinking and a 524,288-token context. It also specifies
the hosted model ID `MiniCPM5-15B-A2.5B` at `https://api.modelbest.cn/v1`.
The Base, Midtrain and SFT checkpoints are earlier training stages. DSpark
is a draft model used with the final checkpoint.

## December 30, 2026 audit

[OpenBMB's release log](https://github.com/OpenBMB/MiniCPM-o/blob/main/README_zh.md)
dates the MiniCPM-o 5.5 API to December 23 and the open-weight release to
December 29. The [global API guide](https://platform.modelbest.ai/console/docs/api/o5_5)
and [mainland China guide](https://platform.modelbest.cn/console/docs/api/o5_5)
document the `MiniCPM-o-5.5` realtime WebSocket selector. The
[Apache 2.0 weight card](https://huggingface.co/openbmb/MiniCPM-o-5_5),
[weight upload](https://huggingface.co/openbmb/MiniCPM-o-5_5/commit/a8fb4fcb80a2ba19c85b46196a8f9a2c8e9ca79c)
and [configuration](https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/main/config.json)
establish the downloadable checkpoint, its input and output modalities, and
a 262,144-token local position limit. The hosted limit is unspecified. The
[official collection](https://huggingface.co/collections/openbmb/minicpm-o-55)
lists GGUF, AWQ and GPTQ builds of the same model. DSpark is a speculative
decoding draft for the text/vision path.
