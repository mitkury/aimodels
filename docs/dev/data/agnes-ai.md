# Agnes AI

The publisher's [company profile](https://sg.linkedin.com/company/agnesaisapiens)
lists Singapore and its 2024 founding year. Its December 31 releases contain
[Agnes 3.1 Flash](https://huggingface.co/Agnes-AI/Agnes-3.1-Flash/commit/36d6568bac65b590c1f234d60c152eef0b947c53)
and [Agnes 3.1 Pro](https://huggingface.co/Agnes-AI/Agnes-3.1-Pro/commit/0521057d7bb82205665fc6e2f195189d3934f7dc)
weights, with 37 and 139 shards respectively. Both model cards document
text, image and video input, adjustable thinking, and tool calling. The
[Flash config](https://huggingface.co/Agnes-AI/Agnes-3.1-Flash/blob/main/config.json)
specifies 1,048,576 positions and the card states Apache 2.0. The
[Pro config](https://huggingface.co/Agnes-AI/Agnes-3.1-Pro/blob/main/config.json)
specifies 1,000,000 positions with YaRN over a 262,144-token base window, and
the [Pro weights](https://huggingface.co/Agnes-AI/Agnes-3.1-Pro/blob/main/LICENSE)
carry the Qwen Community License 1.0.

## January 2, 2027 audit

The [Flash API guide](https://wiki.agnes-ai.com/en/docs/agnes-31-flash) and
[Pro API guide](https://wiki.agnes-ai.com/en/docs/agnes-31-pro) document the
`agnes-3.1-flash` and `agnes-3.1-pro` selectors at
`https://apihub.agnes-ai.com/v1` for eligible accounts. Both documents give a
hosted maximum output of 65,536 tokens. The existing checkpoint IDs stay
canonical and map to the two hosted IDs.
