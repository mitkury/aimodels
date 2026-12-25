# Anthropic

Official sources:

- Models overview:
  https://platform.claude.com/docs/en/about-claude/models/overview
- Models API:
  https://platform.claude.com/docs/en/api/models/list
- Claude Opus 5 details:
  https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5
- Claude Platform release notes:
  https://platform.claude.com/docs/en/release-notes/overview

Anthropic released `claude-opus-5` on July 24, 2026 with a one-million-token
context window and 128,000-token maximum output. Anthropic documents the same
model on Bedrock as `anthropic.claude-opus-5`; keep that provider spelling in
the Bedrock mapping.

## September 9, 2026 audit

[Model overview](https://platform.claude.com/docs/en/about-claude/models/overview)
and [release notes](https://platform.claude.com/docs/en/release-notes/overview)
establish the September 1 release of `claude-fable-5-1` and
`claude-mythos-5-1`, with one-million-token context, 128,000-token output,
vision, thinking, tools, and structured output. Mythos remains restricted to
Project Glasswing participants; catalog presence does not imply unrestricted
access. Only Fable 5.1 was verified on OpenRouter.

## November 2, 2026 audit

The [model overview](https://platform.claude.com/docs/en/models/overview)
lists Opus, Sonnet, and Haiku 5.5 with exact native and Bedrock IDs, 1M context,
128K synchronous output, vision, tools, and thinking. The
[release notes](https://platform.claude.com/docs/en/release-notes/overview)
establish September 22, September 28, and October 7 launches. Preserve the
hyphenated creator IDs; OpenRouter uses dotted 5.5 IDs. Do not treat the
300K batch/beta output limit as the default synchronous limit.

## November 9, 2026 audit

[Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview)
establish Fable 5.2 and Mythos 5.2 with the same modalities and limits as Fable
5.1. Mythos requires organization verification. The
[model overview](https://platform.claude.com/docs/en/models/overview)
documents Fable's Bedrock ID. OpenRouter lists Fable only.

The [deprecation schedule](https://platform.claude.com/docs/en/about-claude/model-deprecations)
confirms that Opus 4 and Sonnet 4 retired on June 15, 2026. Keep their records
for historical lookup and remove Anthropic-native availability.

## November 12, 2026 audit

The [Bedrock Mythos 5.2 card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-mythos-5-2.html)
documents the base model ID `anthropic.claude-mythos-5-2`. Bedrock exposes it
through regional and global inference profiles for approved organizations.

## November 24, 2026 audit

The [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview)
announce that `claude-opus-4-5-20251101` and its `claude-opus-4-5` alias will
retire from the Claude API on January 22, 2027. The routes remain active during
the deprecation window, so no provider exclusion is applied yet.

## November 30, 2026 audit

The [lifecycle table](https://platform.claude.com/docs/en/about-claude/model-deprecations)
marks `claude-opus-4-1-20250805` retired on August 5. Exclude it from the
native provider and retain its historical record and verified OpenRouter
route. Claude Sonnet 4.5 is scheduled for retirement on November 30 and
still appeared as Deprecated in the lifecycle table during this audit.
OpenRouter continued to list its Sonnet 4.5 endpoints.

## December 1, 2026 audit

The [November 30 Claude API release notes](https://platform.claude.com/docs/en/release-notes/overview)
confirm retirement of `claude-sonnet-4-5-20250929` and its alias
`claude-sonnet-4-5`. [OpenRouter's live endpoint list](https://openrouter.ai/api/v1/models/anthropic/claude-sonnet-4.5/endpoints)
still lists Amazon Bedrock. The [Bedrock model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-4-5.html)
documents `us.anthropic.claude-sonnet-4-5-20250929-v1:0` as the US
inference profile and marks the model Legacy through April 8, 2027 in
commercial regions.

## December 22, 2026 audit

The [December 21 release notes](https://platform.claude.com/docs/en/release-notes/overview#december-21-2026)
and cards for [Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/overview)
and [Sonnet 5.6](https://platform.claude.com/docs/en/models/sonnet-5-6/overview)
establish `claude-opus-5-6` and `claude-sonnet-5-6`, each with text and image
input, 1,000,000 context tokens, and 128,000 output tokens. The native
selectors also apply to Foundry and [Google Cloud Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes).
The [Bedrock documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)
and model cards establish Bedrock Runtime availability. The migration guides
document the global profile selectors `global.anthropic.claude-opus-5-6`
and `global.anthropic.claude-sonnet-5-6`.

[OpenRouter's model list](https://openrouter.ai/api/v1/models) and
[Vercel AI Gateway](https://vercel.com/changelog/claude-opus-5-6-and-claude-sonnet-5-6-now-available-on-ai-gateway)
use `anthropic/claude-opus-5.6` and `anthropic/claude-sonnet-5.6`.
Vercel also serves a separate `-batch` selector for each.

## December 24, 2026 audit

The [OpenRouter model list](https://openrouter.ai/api/v1/models) lists
`anthropic/claude-opus-5.6:batch` and `anthropic/claude-sonnet-5.6:batch`.
The [Databricks Unity Gateway model list](https://docs.databricks.com/aws/en/machine-learning/foundation-model-apis/supported-models)
documents `system.ai.claude-opus-5-6` and `system.ai.claude-sonnet-5-6`
as the model service names.

[Amazon Bedrock's December 23 update](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-ug-doc-history.html)
adds the EU geographic cross-Region profile
`eu.anthropic.claude-fable-5-2`. The
[model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5-2.html#model-card-anthropic-claude-fable-5-2-regional-availability)
lists the supported source and destination regions.

## December 25, 2026 audit

The [Bedrock model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-sonnet-5-6.html)
lists `in.anthropic.claude-sonnet-5-6` as the India geographic
cross-Region profile.
