# Tether

Official sources:

- [Company history](https://tether.io/about-us/)
- [QVAC model catalog](https://qvac.tether.io/models)
- [VisionPsy2 announcement](https://tether.io/news/tethers-850m-vision-ai-model-outscored-larger-google-and-liquid-ai-models-in-tests/)

## December 5, 2026 audit

Tether AI Research announced VisionPsy2 on December 3. The release commits
publish Apache 2.0 weights for
[`qvac/VisionPsy2-850M`](https://huggingface.co/qvac/VisionPsy2-850M/commit/d62083d5a11b197c480da3fd43822105eb3939d1)
and [`qvac/VisionPsy2-490M`](https://huggingface.co/qvac/VisionPsy2-490M/commit/5c385a3d2e2d5bb319bd9b9c31bbcb37608ac244).
Both accept text and images, support multi-turn dialogue, and use the model
cards' documented 131,072-token context. GGUF files package the same models
for local inference. No hosted selector was verified.
