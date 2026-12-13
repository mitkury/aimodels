# Aleph Alpha

The [November 23 announcement](https://aleph-alpha.com/en/news/kolibri-1-1-release/)
and [weight release](https://huggingface.co/Aleph-Alpha/Kolibri-1.1/commit/e9515166e22131ef3f3f486127fe89b96c2a0e2c)
establish the Apache-2.0 checkpoint `Aleph-Alpha/Kolibri-1.1`. Its
[model card](https://huggingface.co/Aleph-Alpha/Kolibri-1.1) documents
262,144 native tokens, optional extension to 1,048,576 tokens, reasoning,
and tool calling in vLLM. The catalog uses the native limit.
[Aleph Alpha's newsroom](https://aleph-alpha.com/en/news/) documents the
company's founding and location.

## December 13, 2026 audit

The [December 12 announcement](https://aleph-alpha.com/en/blog/bienenelfe-mini/)
and [release dates](https://aleph-alpha.com/en/model-documentation/) identify
the three Apache 2.0 repositories
[`Aleph-Alpha/Bienenelfe-Mini-Base`](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base/commit/ca0c0bf6b45edd798bd734d51e047a29ae3df9cc),
[`Aleph-Alpha/Bienenelfe-Mini-SFT`](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT/commit/ed1206971b5c989fc99184adb6b55be824337e21),
and [`Aleph-Alpha/Bienenelfe-Mini`](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini/commit/ac68e8c826de5646c44fd1f5e1ecb5e02bb6781f).
The Base checkpoint was released December 8 and the SFT and RL checkpoints
December 12. The [model card](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini)
documents a native 262,144-token context, optional extension to 1,048,576
tokens, English and German, and reasoning and tool calling for the
post-trained releases. The final distillation checkpoint is an
[`rl-opd-step2000-bf16` revision](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini/tree/rl-opd-step2000-bf16)
of the RL repository. GGUF files are alternate formats.
