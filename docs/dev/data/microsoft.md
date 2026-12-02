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
