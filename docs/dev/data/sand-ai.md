# Sand.ai

The [company profile](https://sand.ai/about-us/), [Shanghai government profile](https://desk.sh.gov.cn/pdfpt/gzdt/20261106/edec8ddbe22e4ad1a20b09ecdebe6a17.html),
and [corporate disclosure](https://static.cninfo.com.cn/finalpage/2026-09-29/1225587991.PDF)
identify the research company and date its founding to January 2024.

The [December 28 MAGI-2 weight upload](https://huggingface.co/sand-ai/MAGI-2/commit/43a3c128df8df62625dde2742306ce401c3cef34)
publishes the audio-video checkpoint under the
[MAGI Model Community License](https://huggingface.co/sand-ai/MAGI-2/blob/main/LICENSE).
The downloadable weights require separate permission for commercial use.
The [reference implementation](https://github.com/SandAI-org/MAGI-2)
documents 540p and 720p local outputs from text and optional visual or
audio references. TurboVAED is the companion video decoder.

Sand's [international API](https://platform.sand.ai/docs/get-started)
and [China API](https://platform.sandai.cn/docs/api-reference/)
serve `magi-2` with synchronized audio and 1080p video. The China
API reference separately specifies `magi-2-5` for MAGI-2.5, with
up to 50 reference images, 10 reference videos and 10 reference audio
clips. The [international pricing table](https://platform.sand.ai/docs/model-pricing/)
lists `magi-2` and the [China pricing table](https://platform.sandai.cn/docs/model-pricing/)
covers both releases.
