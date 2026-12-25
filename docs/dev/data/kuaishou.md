# Kuaishou Technology

[Kuaishou's investor FAQ](https://kuaishou.gcs-web.com/investor-resources/investor-faqs/)
identifies its headquarters in Beijing. Its
[company overview](https://kuaishou.gcs-web.com/esg) dates the original
Kuaishou product to 2011.

## December 15, 2026 audit

The [Kling 4.5 Preview API specification](https://docs.qingque.cn/d/home/eZQBGBxcjuYxcvVEF5y4g768H?identityId=2W41rGHryho)
documents the restricted beta at `api-singapore.klingai.com`. It uses
`kling-4.5-preview` in the text-to-video, image-to-video, and draft-to-video
request paths. The preview supports synchronized audio and video output,
480p drafts and 1080p final video, with up to 45 seconds of generation.

## December 20, 2026 audit

The [Vercel AI Gateway release](https://vercel.com/changelog/kling-4-5-preview-now-available-on-ai-gateway)
and [model-list API](https://ai-gateway.vercel.sh/v1/models) verify
`klingai/kling-4.5-preview`, with 1080p or 480p draft video and native audio.

## December 25, 2026 audit

Alibaba's December 25 [release log](https://help.aliyun.com/en/model-studio/newly-released-models)
and [Kling API reference](https://help.aliyun.com/en/model-studio/kling-video-generation-api-reference/)
verify `kling/kling-v4.5-preview-video-generation`,
`kling/kling-v4-flash-video-generation`, and
`kling/kling-v4-flash-omni-reference-video-generation`. Both Flash
routes produce 720p video with audio. The Omni route also accepts video
references and source-video editing. The [Runway API catalog](https://docs.dev.runwayml.com/guides/models/)
lists `kling_4_5` and `kling_4_flash`. Runway's Flash route includes
reference video and editing, so it maps to the multimodal Flash record.
