# EcoGPT

The December 29 [Hugging Face weight release](https://huggingface.co/ecogpt/preemptive-prompter/commit/93146c7530f4db39c6145b8b35329e1a63d1cf74)
publishes a 1.1M-parameter on-device model that scores whether a draft is
ready to send. The [model card](https://huggingface.co/ecogpt/preemptive-prompter) describes
a character encoder over the end of the draft and additional input features.
The [local API](https://huggingface.co/ecogpt/preemptive-prompter/blob/main/source/docs/api.md)
returns readiness scores and can propose a word ending of up to 14 letters.
The included
[license](https://huggingface.co/ecogpt/preemptive-prompter/blob/main/LICENSE) allows
noncommercial use. The December 31
[Typed v2 update](https://huggingface.co/ecogpt/preemptive-prompter/commit/8b9858a0bf0758ad251181f411c58b573affc66a)
adds optional weights and keeps the original weights as the default.
