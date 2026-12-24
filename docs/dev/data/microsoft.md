# Microsoft

Official sources:

- [Company history](https://news.microsoft.com/facts-about-microsoft/)
- [Azure LLM Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/llm-speech)
- [Azure fast transcription](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/fast-transcription-create)

## December 2, 2026 audit

Microsoft documents Azure LLM Speech as the speech-to-text model behind
enhanced mode on its shared fast transcription endpoint. That API selects it
through an options object. OpenRouter's
[transcription list](https://openrouter.ai/api/v1/models?output_modalities=transcription)
and [endpoint list](https://openrouter.ai/api/v1/models/microsoft/azure-llm-speech/endpoints)
establish a separately selectable `microsoft/azure-llm-speech` route served by
Azure. Use the Microsoft product slug for the canonical record and map the
OpenRouter ID. Azure's existing OpenAI provider does not expose that selector.

## December 4, 2026 audit

Microsoft's [December 3 announcement](https://microsoft.ai/news/mai-transcribe-2-5/)
and [Azure Speech API guide](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe)
verify the public preview of `MAI-Transcribe-2.5`. Select it with
`enhancedMode.model` on a resource's fast transcription endpoint. The
[OpenRouter endpoint](https://openrouter.ai/api/v1/models/microsoft/mai-transcribe-2.5/endpoints)
and [Vercel AI Gateway](https://vercel.com/ai-gateway/models/microsoft/mai-transcribe-2.5)
both accept `microsoft/mai-transcribe-2.5`.

## December 7, 2026 audit

The public [Sico-GUI 0.8B](https://huggingface.co/microsoft/Sico-GUI-0.8B),
[2B](https://huggingface.co/microsoft/Sico-GUI-2B),
[4B](https://huggingface.co/microsoft/Sico-GUI-4B), and
[9B](https://huggingface.co/microsoft/Sico-GUI-9B) cards document MIT
checkpoints with shared 262,144-token contexts. Each consumes a screenshot
and text instructions and generates reasoning, a summary, and an XML-tagged
UI action as text. The [9B revision history](https://huggingface.co/microsoft/Sico-GUI-9B/commits/main)
records the December 4 weight upload. No hosted route or dedicated function
calling API was verified.

## December 24, 2026 audit

[Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision)
documents the `Microsoft-Decision-1.1` model and Decision API.
[LiveKit Inference](https://docs.livekit.io/agents/models/decision/)
documents its hosted route as `microsoft/decision-1` and identifies it as
Microsoft Decision 1.1.
