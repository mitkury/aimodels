# Recursive Superintelligence

Official sources:

- [Recursive](https://recursive.com/)
- [Flint 1.1 model card](https://huggingface.co/RecursiveSI/flint-v1.1)
- [Flint 1.1 weight release](https://huggingface.co/RecursiveSI/flint-v1.1/commit/db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469)

## December 3, 2026 audit

Recursive published the Apache 2.0 checkpoint `RecursiveSI/flint-v1.1`
on December 2. The card documents text chat with reasoning and native tool
calling, using a shared 262,144-token window.
[OpenRouter](https://openrouter.ai/recursive/flint-v1.1%3Afree)
serves the versioned route `recursive/flint-v1.1:free`. Its moving
`~recursive/flint-latest:free` route is not a fixed model selector.

## December 7, 2026 audit

[Ollama's library](https://ollama.com/library/flint-1.1) documents the
local chat selector `flint-1.1` for the existing Flint 1.1 checkpoint.
