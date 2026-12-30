# Recraft

Recraft's [November 13 changelog](https://recraft.canny.io/changelog)
announces V4.1 Flash V2 as `recraftv4_1_flash_v2` on the
[image API](https://www.recraft.ai/docs). The
[endpoint reference](https://www.recraft.ai/docs/api-reference/endpoints)
supports up to six images per request at the published
[1K sizes](https://www.recraft.ai/docs/api-reference/appendix). [OpenRouter](https://openrouter.ai/recraft/recraft-v4.1-flash-v2)
uses `recraft/recraft-v4.1-flash-v2`.

## December 4, 2026 audit

The [Recraft V2 API card](https://www.recraft.ai/docs/api-reference/models/recraft-v2)
identifies `recraftv2` as the raster selector. The
[API limits](https://www.recraft.ai/docs/api-reference/appendix) give its
supported dimensions, and the generation endpoint accepts up to six images
per request. [OpenRouter](https://openrouter.ai/recraft/recraft-v2) added
`recraft/recraft-v2` for text-to-image on December 3.

## December 30, 2026 audit

[OpenRouter's Recraft V2 page](https://openrouter.ai/recraft/recraft-v2)
states that no provider has served `recraft/recraft-v2` since December 30.
Its [image model list](https://openrouter.ai/api/v1/models?output_modalities=image)
omits the route and the model endpoint returned HTTP 404. The
[native model card](https://www.recraft.ai/docs/api-reference/models/recraft-v2)
still identifies `recraftv2` as the Recraft API selector.
