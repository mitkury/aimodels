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
