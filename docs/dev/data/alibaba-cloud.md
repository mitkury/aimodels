# Alibaba Cloud

The November 25 [Model Studio release log](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/newly-released-models)
lists the Beijing production selector `decision-model`. The [System One API reference](https://help.aliyun.com/en/model-studio/decision-model-api)
specifies 268,288 tokens, text and image inputs, and scores returned by the
`systemone` endpoint. There is no generated text. The hostname requires the
customer's workspace ID and region, so the catalog leaves the static API URL
unset. [Company information](https://www.alibabacloud.com/en/press-room/latest-ai-technologies-and-new-logo-unveiled-by-alibaba-cloud?_p_lc=1)
dates Alibaba Cloud to 2009.

## December 8, 2026 audit

The [Model Studio release log](https://www.alibabacloud.com/help/en/model-studio/newly-released-models)
dates `happywan` and `happywan-prime` to December 7 and the US-only
`happywan-prime-us` selector to December 8. The [video API](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-api-reference)
and [model card](https://www.alibabacloud.com/help/en/model-studio/happywan)
document multimodal input and one video of up to 45 seconds at 480p, 720p,
or 1080p. The [OpenRouter video list](https://openrouter.ai/api/v1/models?output_modalities=video)
verifies `alibaba/happywan` and `alibaba/happywan-prime`.

The same release log adds global scope in Singapore for `wan3.0-video` and
`wan3.0-video-prime`, originally listed on August 6 and 20. The
[Wan 3.0 API guide](https://help.aliyun.com/en/model-studio/wan3-video-generation-guide)
documents multimodal input and video generation for both selectors.

## December 10, 2026 audit

The Vercel AI Gateway [model list](https://ai-gateway.vercel.sh/v1/models)
and its [HappyWan](https://vercel.com/ai-gateway/models/alibaba/happywan)
and [HappyWan Prime](https://vercel.com/ai-gateway/models/alibaba/happywan-prime)
pages verify `alibaba/happywan` and `alibaba/happywan-prime`.

## December 19, 2026 audit

[Runway's December 18 changelog](https://docs.dev.runwayml.com/changelog/)
and [model catalog](https://docs.dev.runwayml.com/guides/models/)
verify `happywan_prime`, now with 4K SDR and HDR on its video endpoints.
The model is mapped to the existing `happywan-prime` record.

## December 25, 2026 audit

The [Model Studio release log](https://help.aliyun.com/en/model-studio/newly-released-models)
and [HappyOyster 1.5 Adventure API reference](https://help.aliyun.com/en/model-studio/happyoyster-adventure-instruct-travel-api-reference)
verify `happyoyster-1.5-adventure`, a separately selectable interactive
world model. The [overview](https://help.aliyun.com/en/model-studio/happyoyster-overview)
describes text and first-frame image input and one live video stream.
The 1.5 release supports 480p and 720p and sessions up to 10 minutes.

The December 25 [HappyShrimp 2.0 model card](https://help.aliyun.com/zh/model-studio/happyshrimp-2-0)
lists `happyshrimp-2.0` in Beijing, text and audio input, and 10-second to
10-minute audio outputs.

## January 2, 2027 audit

Alibaba's Accio team [announced SkyCUA-27B](https://github.com/Accio-org/SkyCUA)
on December 31. The [weight upload](https://huggingface.co/Accio-Lab/SkyCUA-27B/commit/cde27c331df6be7c5580b0b238f8cfcdcf8c7caa)
contains the vision-language backbone and the separate action policy under
Apache 2.0. The local runtime accepts text and screenshots and produces a
structured proposed action. It supports explicit reasoning for harder
steps. The complete bundle's context and a hosted selector are unspecified.
