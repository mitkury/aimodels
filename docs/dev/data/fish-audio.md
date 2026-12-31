# Fish Audio

Official sources:

- [Company profile](https://www.linkedin.com/company/fish-audio)
- [API reference](https://docs.fish.audio/api-reference/introduction)
- [S3 Pro release](https://fish.audio/blog/fish-audio-s3-pro/)
- [Transcribe 2 release](https://fish.audio/blog/fish-audio-transcribe-2/)

## December 3, 2026 audit

Fish Audio released `s3-pro`, `transcribe-2-pro`, and
`transcribe-stream-2` on December 2. The `s3-pro-free` selector serves the
same model on a free tier. The captioning APIs use `transcribe-2-pro` at
`POST /v1/asr` for recordings and `transcribe-stream-2` on the realtime
WebSocket. The file model accepts recordings up to 60 minutes. Fish Audio
announced that `transcribe-1` will retire on December 31.
[Vercel AI Gateway](https://vercel.com/changelog/fish-audio-s3-pro-and-transcribe-2-pro-now-available-on-ai-gateway-for-free)
lists `fish-audio/s3-pro` and `fish-audio/transcribe-2-pro`.

## December 15, 2026 audit

[Fish Audio's December 14 release](https://fish.audio/blog/fish-audio-realtime1-mini/)
publishes [Thinker](https://huggingface.co/fishaudio/realtime1-mini-thinker)
and [ATD](https://huggingface.co/fishaudio/realtime1-mini-atd). The Thinker
[weight update](https://huggingface.co/fishaudio/realtime1-mini-thinker/commit/e20e9c4027d9)
and ATD [initial release commit](https://huggingface.co/fishaudio/realtime1-mini-atd/commit/86d58f08907d)
contain downloadable weights under the Fish Audio Community License v1.1.
The Thinker accepts text and speech, reasons over a 262,144-token context,
and returns text or tool calls. ATD classifies turns from streaming speech.
The published voice-agent stack also uses a separate TTS model for audio
output. Both checkpoint records are for self-hosting.

## December 19, 2026 audit

Fish Audio's [developer catalog](https://fish.audio/app/developers/) and
[Drama 3 launch](https://fish.audio/blog/fish-audio-drama-3/) verify native
TTS selectors `s2.1-pro` and `drama-3`. The December 17
[Runway changelog](https://docs.dev.runwayml.com/changelog/) adds them as
`fish_s2_1_pro` and `fish_drama_3`, with 5,000-character limits on Runway.

## December 22, 2026 audit

The [Fish Realtime API](https://docs.fish.audio/features/fish-realtime) uses
`realtime-1-mini` on its full-duplex speech WebSocket. Its
[realtime agent guide](https://docs.fish.audio/agents/build/realtime-mode)
documents client-side execution of its tool calls. This hosted voice model
includes speech output beyond the downloadable Thinker checkpoint.

## December 31, 2026 audit

[Runware's December 30 changelog](https://runware.ai/docs/changelog/models/2026)
lists `fishaudio:drama@3` with text-to-speech and reference audio.
