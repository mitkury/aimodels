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
