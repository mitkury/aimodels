# Lightricks

[Lightricks](https://www.lightricks.com/about) develops LTX. The
[LTX API](https://docs.ltx.io/welcome/) exposes separate asynchronous
video operations through
[`/v2/video-alpha-gen`](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-video-alpha-gen),
[`/v2/video-layout-to-render`](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-video-layout-to-render),
and [`/v2/video-to-video-hdr`](https://docs.ltx.io/changelog/2026/4/23).
Their output size follows the source. Alpha Gen also returns a matte, and
SDR to HDR also returns EXR frames for grading. Layout to Render takes a
reference image and a text prompt and can preserve the source audio.

[Runware's December 31 launch](https://runware.ai/docs/changelog/models/2026)
lists these operations as `lightricks:ltx@alpha-gen`,
`lightricks:ltx@layout-to-render`, and `lightricks:ltx@sdr-to-hdr`.
The hosted selectors are distinct from the downloadable
[IC-LoRA adapters](https://docs.ltx.io/open-source-model/integration-tools/ic-lo-ra-adapters/),
which have their own input contracts and license terms.
