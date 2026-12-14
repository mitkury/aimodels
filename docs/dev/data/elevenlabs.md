# ElevenLabs

- [Company background and founding year](https://elevenlabs.io/docs/help-center/other/what-is-eleven-labs)
- [Eleven Labs Inc. US address](https://elevenlabs.io/contact-legal)
- [Model catalog](https://elevenlabs.io/docs/overview/models/)

## December 14, 2026 audit

The [December 10 launch](https://www.youtube.com/watch?v=8dmiaYh0cMk) confirms
Voice Changer v2 availability in ElevenAPI. The
[API quickstart](https://elevenlabs.io/docs/eleven-api/guides/cookbooks/voice-changer)
sets `model_id` to `eleven_voice_changer_v2` at the
[`/v1/voice-changer/{voice_id}` endpoint](https://elevenlabs.io/docs/api-reference/speech-to-speech/convert).
[ElevenLabs documents](https://elevenlabs.io/docs/overview/capabilities/voice-changer)
audio input and output, with a five-minute input segment limit. The API
defaults to the older `eleven_english_sts_v2` if the model ID is omitted.
