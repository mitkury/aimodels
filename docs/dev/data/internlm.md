# Shanghai Artificial Intelligence Laboratory

The [Sage S2.1 Flash model card](https://huggingface.co/internlm/Sage-S2.1-Flash)
documents MIT weights, text chat, and tool use. Its
[FP8 checkpoint](https://huggingface.co/internlm/Sage-S2.1-Flash-FP8)
contains another precision of the same model. No hosted route is documented.

## November 29, 2026 audit

The [Sage-Med-Preview card](https://huggingface.co/internlm/Sage-Med-Preview)
documents a vision-language research checkpoint with image and text input and
text output. The [November 27 weight commit](https://huggingface.co/internlm/Sage-Med-Preview/commit/2e00734949f34d89f253663981e93dd3aaaf12d7)
publishes the weights. Its [configuration](https://huggingface.co/internlm/Sage-Med-Preview/blob/main/config.json)
sets 262,144 text positions, and the deployment recipe tests 32,768 tokens.
The weight repository has no declared license. The catalog leaves the license
unset.
