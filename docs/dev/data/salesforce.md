# Salesforce

The [SOV-Transcribe-1 model card](https://huggingface.co/salesforce-sovereign-intelligence/SOV-Transcribe-1)
documents Apache-2.0 weights, 16 kHz audio input with optional text
instructions, and transcription output. The DFlash checkpoint is an
optional speculative-decoding companion used with the primary model.

## December 5, 2026 audit

[Salesforce's December 3 release](https://huggingface.co/blog/salesforce-sovereign-intelligence/sov-omni-1-mini)
and the [weight upload](https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini/commit/ef1022a80160e86b54e393b6d8d975331e528136)
establish the Apache 2.0 checkpoint `salesforce-sovereign-intelligence/SOV-Omni-1-Mini`.
The [model card](https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini)
specifies audio and text input, text and tool-call output, optional reasoning,
and a supported 32K-token context. The base language configuration advertises
a larger position count. Use the model card's supported limit.

## December 29, 2026 audit

[DeepInfra's serving card](https://deepinfra.com/salesforce-sovereign-intelligence/SOV-Omni-1-Mini)
documents the exact `salesforce-sovereign-intelligence/SOV-Omni-1-Mini`
selector at `api.deepinfra.com/v1/openai` for the existing checkpoint.
