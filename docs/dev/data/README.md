# Creator sources

These pages record the first-party sources used to maintain creator-owned model
metadata. Read the page that matches the model file being changed:

- [0G Foundation](./0g.md)
- [Agnes AI](./agnes-ai.md)
- [Ajax (PewDiePie)](./ajax.md)
- [Alibaba Cloud](./alibaba-cloud.md)
- [Aleph Alpha](./aleph-alpha.md)
- [Allen Institute for AI](./allenai.md)
- [Amini](./amini.md)
- [Ant Group](./antgroup.md)
- [Apodex](./apodex.md)
- [APUS AI](./apus.md)
- [Arcee AI](./arcee-ai.md)
- [AssemblyAI](./assemblyai.md)
- [Anthropic](./anthropic.md)
- [Amazon Web Services](./aws.md)
- [Baidu](./baidu.md)
- [Baseten](./baseten.md)
- [BharatGen](./bharatgen.md)
- [Black Forest Labs](./black-forest-labs.md)
- [ByteDance Seed](./bytedance.md)
- [China Telecom TeleAI](./china-telecom.md)
- [Cloudflare](./cloudflare.md)
- [Cohere](./cohere.md)
- [Decagon](./decagon.md)
- [DeepSeek](./deepseek.md)
- [Deepgram](./deepgram.md)
- [EcoGPT](./ecogpt.md)
- [ElevenLabs](./elevenlabs.md)
- [EverWorld](./everworld.md)
- [Fish Audio](./fish-audio.md)
- [Fortytwo](./fortytwo.md)
- [General Reasoning](./general-reasoning.md)
- [Google](./google.md)
- [HeyGen](./heygen.md)
- [IBM](./ibm.md)
- [Ideogram](./ideogram.md)
- [ILLUIN Technology](./illuin.md)
- [Inworld AI](./inworld.md)
- [JetBrains](./jetbrains.md)
- [Kakao](./kakao.md)
- [Kanzhun (Nanbeige LLM Lab)](./kanzhun.md)
- [Kimi](./kimi.md)
- [KittenML](./kittenml.md)
- [KRAFTON](./krafton.md)
- [Krea](./krea.md)
- [Kuaishou Technology](./kuaishou.md)
- [LAION](./laion.md)
- [LangChain](./langchain.md)
- [Levanto Labs](./levanto.md)
- [LG AI Research](./lgai.md)
- [Lightricks](./lightricks.md)
- [Liquid AI](./liquid.md)
- [LLM-jp](./llm-jp.md)
- [Loyal AI](./loyal.md)
- [Meta](./meta.md)
- [MagicPath](./magicpath.md)
- [Meituan](./meituan.md)
- [Microsoft](./microsoft.md)
- [MiniMax](./minimax.md)
- [Mistral](./mistral.md)
- [Nace.AI](./nace-ai.md)
- [Neuphonic](./neuphonic.md)
- [Nipux](./nipux.md)
- [NVIDIA](./nvidia.md)
- [OpenAI](./openai.md)
- [OpenBMB](./openbmb.md)
- [Parakeet Inc.](./parakeet.md)
- [PatientDesk AI (Spero)](./patientdesk.md)
- [Perplexity](./perplexity.md)
- [Prime Intellect](./prime-intellect.md)
- [PrismML](./prismml.md)
- [Pulse](./pulse.md)
- [Qwen](./qwen.md)
- [RadixArk](./radixark.md)
- [Recraft](./recraft.md)
- [Recursive Superintelligence](./recursive.md)
- [Resemble AI](./resemble-ai.md)
- [River AI](./river-ai.md)
- [Sabi](./sabi.md)
- [Salesforce](./salesforce.md)
- [Sakana AI](./sakana.md)
- [Sand.ai](./sand-ai.md)
- [Sandflow](./sandflow.md)
- [Sarvam AI](./sarvam.md)
- [ScaleDown](./scaledown.md)
- [Sber](./sber.md)
- [Semantic Router Labs](./vllm-sr.md)
- [SenseTime](./sensetime.md)
- [Shanghai Artificial Intelligence Laboratory](./internlm.md)
- [Shanghai Innovation Institute (OpenMOSS)](./shanghai-innovation-institute.md)
- [ShengShu Technology](./shengshu.md)
- [Simeron Technologies](./simeron.md)
- [Soket AI](./soket.md)
- [Sourceful](./sourceful.md)
- [StepFun](./stepfun.md)
- [Subquadratic](./subq.md)
- [Thinking Machines Lab](./thinkingmachines.md)
- [Tencent](./tencent.md)
- [The Biological Computing Co.](./tbc.md)
- [Tether](./tether.md)
- [TimeDomain (ACE Music)](./timedomain.md)
- [T-Tech](./t-tech.md)
- [TÜBİTAK BİLGEM](./tubitak.md)
- [TypeSafe AI](./typesafe.md)
- [Upstage](./upstage.md)
- [Valendra Tech](./valendra.md)
- [Xiaomi](./xiaomi.md)
- [Xmax AI](./xmax.md)
- [xAI](./xai.md)
- [Z.ai](./zai.md)
- [Zyphra](./zyphra.md)

Creator documentation establishes model identity and intrinsic capabilities. It
does not establish availability or an ID on a third-party provider. Verify those
facts against the provider's own documentation and store them in
`data/providers/`.

Prefer a direct model page, model card, release announcement, or API model-list
endpoint over search results and third-party indexes. Record conflicts or
uncertainty rather than guessing.

## Broad audit notes

The catalog was reviewed across the major first-party model platforms on
2026-07-21. ByteDance Seed 2.0 was not added: the official launch material says
the family is available through Volcano Engine, but it does not establish a
stable, direct API model ID independent of a customer deployment endpoint. Add
it once first-party API documentation provides that identifier and its limits.


On 2026-09-09, the follow-up audit focused on releases since August 13 and
missing generally useful models from known creators. It added 31 records
across 13 creators, including a few older omissions. Creator pages above record
the exact sources, access restrictions, and intentionally unknown fields.
OpenRouter and Tencent mappings were checked independently of creator claims.

Kimi K2.7 Code Highspeed was already an alias of the Code model and was not
duplicated. Meta Spark remains proprietary; the already-cataloged Glimmer is
open-weight. Qwen and Cohere checkpoint IDs are excluded from native API
availability unless the provider actually serves those identifiers.

Research-focused GUI, driving, math, and retrieval checkpoints were deferred
for a dedicated audit of their task-specific metadata and serving support.
This update does not claim complete coverage of every experimental checkpoint
or every older provider listing. Unknown dates/limits remain unset rather than
being inferred from repository timestamps, rounded labels, or nearby models.

## September 16, 2026 follow-up

Compared against the September 9 catalog addition and September 10 provider
cleanup, with an inclusive September 9–16 discovery window. Added two Gemini
3.8 Live models (September 15), GPT-Live 1 and DeepSeek V4.1 Flash (September
10), and the missed North Small Translate release (September 9).

The current official catalogs/release pages for
[Anthropic](https://platform.claude.com/docs/en/release-notes/overview),
[Meta](https://dev.meta.ai/docs/models.md),
[Qwen](https://www.alibabacloud.com/help/en/model-studio/text-generation-model),
[Z.ai](https://docs.z.ai/release-notes/new-released),
[xAI](https://docs.x.ai/developers/release-notes),
[Mistral](https://docs.mistral.ai/resources/changelogs),
[MiniMax](https://platform.minimax.io/docs/release-notes/models),
[Kimi](https://platform.kimi.ai/docs/models),
[Thinking Machines](https://tinker-docs.thinkingmachines.ai/tinker/models/),
[Amazon Nova](https://docs.aws.amazon.com/nova/latest/nova2-userguide/what-is-nova-2.html),
and [Xiaomi](https://mimo.mi.com/docs/zh-CN/quick-start/summary/model)
did not establish further new model IDs released within this window.
Recent first-party Hugging Face listings for Qwen and StepFun showed no new
checkpoints in the window; NVIDIA additions were specialist vision artifacts
or third-party quantizations, not new general-purpose Nemotron models.

The [Baidu model list](https://intl.cloud.baidu.com/en/doc/qianfan/s/7m95lyy43-intl-en)
now documents `ernie-5.1`, resolving the earlier missing-ID concern, but the
release predates this sweep and remains a follow-up catalog omission.
Tencent's release-history page could not be retrieved; its
[current Token Plan overview](https://cloud.tencent.com/document/product/1823/130060)
still lists Hy4 Preview. No new Tencent mappings were inferred from that
limited evidence. This is a scoped release check, not a complete historical
catalog or provider-retirement audit.

## November 12, 2026 audit

Compared the November 9 catalog with current creator release notes, model
catalogs, and serving-provider listings through November 12. Added Google,
Qwen, Thinking Machines, MiniMax, ByteDance, and Baidu models. Existing
Claude Fable 5.2, GPT Image 2.6, Muse Ember, K-EXAONE 2.5, and Ling 3.2 Flash
records were already present. Provider routes and their sources are recorded
in the corresponding creator notes.

The review included [Ant Ling](https://developer.ant-ling.com/en/docs/getting-started/changelog),
[Anthropic](https://platform.claude.com/docs/en/release-notes/overview),
[Amazon Nova](https://docs.aws.amazon.com/nova/latest/nova2-userguide/what-is-nova-2.html),
[Baidu](https://ernie.baidu.com/research/),
[Cohere](https://docs.cohere.com/v2/changelog),
[DeepSeek](https://api-docs.deepseek.com/updates/),
[Google](https://aistudio.google.com/docs/changelog),
[Moonshot](https://platform.kimi.ai/docs/models),
[LG AI Research](https://docs.exaone.ai/en/docs/models),
[Liquid AI](https://docs.liquid.ai/api/models),
[LongCat](https://longcat.chat/platform/docs/ChangeLog.html),
[Meta](https://dev.meta.ai/docs/models.md),
[MiniMax](https://platform.minimax.io/docs/release-notes/models),
[Mistral](https://docs.mistral.ai/resources/changelogs),
[NVIDIA](https://build.nvidia.com/models),
[OpenAI](https://developers.openai.com/api/docs/changelog),
[Qwen](https://help.aliyun.com/en/model-studio/models),
[StepFun](https://platform.stepfun.com/),
[Tencent](https://cloud.tencent.com/document/product/1823/130060),
[Thinking Machines](https://tinker-docs.thinkingmachines.ai/tinker/models/),
[xAI](https://docs.x.ai/developers/release-notes),
[Xiaomi](https://mimo.mi.com/docs/updates/model), and
[Z.ai](https://docs.z.ai/release-notes/new-released). ByteDance's Seed releases
and OpenBMB's published checkpoints were also checked.

Serving checks covered [Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html),
[Groq](https://console.groq.com/docs/models), [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models),
[Ollama](https://ollama.com/search?o=newest), [OpenRouter](https://openrouter.ai/api/v1/models),
[Oracle](https://docs.oracle.com/en-us/iaas/Content/generative-ai/pretrained-models.htm),
and [Together](https://docs.together.ai/docs/serverless/models). The review
focused on recent releases and their routes. Thinking Machines announced
NVIDIA access for Inkling 2 Small, and the NVIDIA listing checked did not
establish its callable API ID. Account-specific deployments and historical
retirements require separate verification.

## November 17, 2026 audit

Reviewed the November 13–17 findings against the November 12 catalog.
Added the verified hosted selectors and open-weight records listed in the
creator notes. [Atlas](https://docs.atlas.worldlabs.ai/images-to-posed-images)
publishes task endpoints without a documented model selector.
[Praxis-1 SO-101](https://huggingface.co/collections/runwayml/praxis-1)
outputs robot control actions, which the catalog cannot represent.
[Edge0 145B and 120B](https://github.com/Edge0-AI/Edge0) have verified local
selectors, but the project information required for a creator entry
could not be verified. Precision variants of the same checkpoint are
documented with the model rather than registered as separate releases.

## November 21, 2026 audit

Compared current creator and provider catalogs with the November 20 catalog.
Added Inkling 2 Mini, Bison 1, Groundhog 1, and DaisyRose 27B with their
verified native, open-weight, OpenRouter, and Ollama selectors. The xAI release
notes also establish that `grok-build-0.1` reached end of life on November 19;
the historical model remains cataloged, but its native route is excluded.

The review rechecked the current OpenAI, Anthropic, Gemini, xAI, DeepSeek,
Qwen, Mistral, Kimi, Bedrock, Together, Groq, Ollama, and OpenRouter catalogs.
OpenRouter's unfiltered endpoint defaults to text-output models, so decision
availability was verified with `output_modalities=all`. Pixtral Large 2502 was
not added: OpenRouter lists a new route, but current first-party Mistral sources
document only the deprecated `pixtral-large-2411`, not a 2502 model identity.

## November 22, 2026 audit

Rechecked current creator and serving catalogs with a 48-hour overlap from the
November 21 audit. Added Gemini 2.5 Flash and Pro TTS preview records with their
native Gemini selectors and OpenRouter audio-speech routes. Added Perplexity's
two contextual embedding checkpoints and their OpenRouter embedding routes;
their open-weight cards do not establish native Perplexity or Hugging Face
serving availability.

The generic `qwen/qwen3-tts-1.7b` OpenRouter route remains deferred because
Qwen's first-party [model card](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base)
publishes several distinct 1.7B TTS checkpoints and does not identify which one
the umbrella route serves. No other verified new
OpenAI, Anthropic, Google, xAI, DeepSeek, Qwen, Mistral, Kimi, Bedrock,
Together, Groq, Ollama, or OpenRouter catalog changes were found in the overlap.

## November 23, 2026 audit

The November 20 Together AI launch and current model page establish
`Qwen/Qwen3-TTS-12Hz-1.7B` as a serverless speech selector for Qwen3 TTS.
Together and OpenRouter both document the same nine preset voices as Qwen's
open-weight `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` checkpoint. Added that
canonical checkpoint with Together and OpenRouter route translations, replacing
the November 22 deferral after the serving identity became verifiable.

Rechecked official OpenAI, Anthropic, Google, xAI, DeepSeek, Qwen, Mistral,
Kimi, Bedrock, Together, Groq, Ollama, and all-modality OpenRouter catalogs over
the November 21–23 overlap. No other new callable model, public-weight release,
or material provider retirement was verified.

## November 24, 2026 audit

Rechecked the November 22–24 overlap against current creator release notes,
model cards, hosting catalogs, and AIModels main. Added Qwen Audio 3.1 Live and
Captioner with their native Model Studio selectors. Added Sarvam AI as a
creator and provider, its two current API selectors, and the open-weight
Sarvam-105B-1711 checkpoint. The creator notes record the exact capability and
availability evidence.

Anthropic announced the future retirement of Claude Opus 4.5 on January 22,
2027; its currently active native routes remain cataloged. Z.ai's GLM-5.4 was
not added: the November 23 launch is limited to ZCode and GLM Coding Plan, while
the official announcement says the general API is coming soon and open weights
will follow after safety hardening. No route was inferred from the app release.

OpenRouter's all-modality model list had no entries newer than November 21.
Current OpenAI, Gemini, xAI, DeepSeek, Mistral, Bedrock, Together, Groq, and
Ollama catalogs did not establish another unrecorded model or route in the
overlap.

## November 25, 2026 audit

Rechecked the November 23–25 overlap from the verified November 24 main commit.
Added OpenAI's four Healthcare Responses API configurations and Google's
allowlisted `gemini-4-neon-cyber-permissive` Agent Platform route. Added
Upstage's `solar-mini-4-5-preview`, the previously missing Solar Pro 4 identity,
and their current OpenRouter routes. The all-modality OpenRouter list also
established the new `xiaomi/mimo-v2.6-flash-mopd` route.

Public-weight coverage added Tencent's three Apache-2.0 Hy-MT3 translation
checkpoints and recorded Baidu's Apache-2.0 ERNIE 5.5 Flash Preview weights on
the existing API model. Alibaba retired `qwen4-max-preview` on November 25;
the old selector now redirects to `qwen4-max`, so Token Plan availability is
mapped to the production model while the historical preview record is kept.

The review also rechecked current Anthropic, xAI, DeepSeek, Mistral, Kimi,
Bedrock, Together, Groq, Ollama, and Hugging Face release sources. OpenAI's
`chat-latest` snapshot update is not a new model identity. No additional
verified callable model or material route change was found in those sources.

## November 26, 2026 audit

Rechecked the overlap from the November 25 audit. Added the verified
Volcengine Voice and OpenRouter speech routes, Alibaba Cloud's System One
selector, KRAFTON's hosted Raon model, and Tencent's hosted translation
selectors. Ollama Cloud's direct Hy4 route was a previously missing mapping.
Creator notes record the additional public checkpoints and the evidence for
local or hosted use.

The OpenAI, Claude Platform, Gemini API, xAI, DeepSeek and Mistral release
notes, Alibaba Model Studio catalogs, and Bedrock, Together, Groq, Ollama
and OpenRouter catalogs were checked. OpenRouter's all-modality and speech
model lists confirmed the Seed-TTS 3.0 route. NVIDIA's November 26 Parse
announcement adds training assets and a speculator to the October model.
Decision Models' changelog shows the core S1 and REAX selectors predate the
recent gateway listings.

## November 27, 2026 audit

Rechecked the overlap from the November 26 audit. Added Sber's public GigaChat
4 and Kandinsky super-resolution weights. Added inclusionAI's LingSante models
and verified Air VL, MedGuard and Ant Digital decision routes. Added public
checkpoints from Amini, Decagon, inclusionAI, PrismML and SenseTime. The
creator notes record source evidence and coverage gaps.

Rechecked OpenAI, Claude Platform, Gemini API, xAI, DeepSeek, Mistral, Alibaba
Model Studio, Bedrock, Together, Groq, Ollama, and OpenRouter's modality lists.
DeepL's [Aure v2 announcement](https://www.deepl.com/en/press-release/aure-v2)
describes an automatic Voice API upgrade. Its [public API specification](https://github.com/DeepL/openapi/blob/main/openapi/openapi.yaml)
does not define a separate model selector for that upgrade.

## November 28, 2026 audit

Rechecked the overlap from the November 27 audit. Added Liquid's d1.3-ultra,
DeepSeek Pro 0813 and the verified revision and Flash serving routes, plus
the Patram 1.5 and RoboRSI-27B weights.

Rechecked the OpenAI, Claude Platform, Gemini API, xAI, DeepSeek, Qwen and
Mistral changelogs and the Bedrock, Together, Groq, Ollama and OpenRouter
catalogs. OpenRouter's current model list still includes the Recraft V4.1
Flash V2 and ERNIE 5.5 Flash Preview routes. AWS's
[Transcribe Turbo announcement](https://aws.amazon.com/about-aws/whats-new/2026/11/transcribe-turbo-preview/)
describes a base-model rollout through the existing API with no new selector.
Tencent's Apexio repository only contained its initial placeholder.

## November 29, 2026 audit

Rechecked the overlap from the November 28 audit. Added the GigaChat 3.5
Omni, GigaAM and Sage-Med public weights. Added MiniMax's selectable H3
video variants and their verified Cloudflare routes. Updated the Ling 3.2
Flash and North Mini Code availability on OpenRouter using its endpoint API.

Rechecked the OpenAI, Claude Platform, Gemini API, xAI, DeepSeek, Model
Studio and Mistral changelogs, plus the Bedrock, Together, Groq and Ollama
catalogs. No other material release or route change was verified.

## November 30, 2026 audit

Rechecked the overlap from the November 29 audit. Added the Qwen Audio Jev
Base and Tiny checkpoints and Ant Group's Qwen3.8-based ZwZ2 checkpoint.
Updated two unavailable provider mappings using the OpenRouter endpoint API
and Claude's lifecycle table. The official Sonnet 4.5 table still marked it as
deprecated on its scheduled retirement date.

Rechecked OpenAI, Claude Platform, Gemini API, xAI, DeepSeek, Model Studio,
Mistral, Bedrock, Together, Groq and Ollama. The [BAAI Innata checkpoint](https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365-OriginalCmd)
is a robotics policy with action outputs the catalog schema cannot represent.
StepFun teased Step 5 and the previously cataloged preview remains the
verified public selector.

## December 1, 2026 audit

Added production Step 5 with OpenRouter and Vercel routes, Liquid d1.3-ultra
on OpenRouter, and the Clipstral and Sing VL S1 27B public checkpoints.
Reconciled the Sonnet 4.5 and GPT Image retirements and Gemini 2.5
redirects with current provider listings. OpenRouter's new Gemini and
Kimi family redirects resolve dynamically, so the catalog retains exact
model-specific mappings.

Rechecked the OpenAI, Claude, Gemini, xAI, DeepSeek, Model Studio, and
Mistral changelogs and the Bedrock, Together, Groq and Ollama catalogs.

## December 2, 2026 audit

Added Amazon Ergo 1.0, the public GLM-5.4 API, NVIDIA's hosted reranker,
Microsoft's Azure LLM Speech route, ScaleDown Toolcall, and the T-Decision-1
and Skill-Venus checkpoints. Reconciled Ling 3.2 Flash availability with
OpenRouter's endpoint API. The creator and provider notes link the evidence
for each change.

Rechecked OpenAI, Claude Platform, Gemini API, xAI, DeepSeek, Model Studio,
Mistral, Bedrock, Together, Groq, Ollama, and OpenRouter's modality lists.
InclusionAI's [UBTree checkpoint](https://huggingface.co/inclusionAI/Qwen3.8-27B-UBTree)
is a speculative drafter that requires a separate target model.
[Ming Image 0.2 Design Layer](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer)
publishes [weights](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer/commit/6690fa1d857cc549564f34de2432d6ece8084a8e)
for image decomposition. Its caller-specified layer count has no documented
maximum, which the current image context schema requires.

## December 3, 2026 audit

Added the two Gemini 4 Live APIs, Fish Audio's S3 Pro and Transcribe 2
models, ByteDance Seed Audio 1.5, the Qwen Audio 3.1 TTS models, and the
Flint 1.1 public checkpoint. Verified new OpenRouter audio routes and
a BytePlus ModelArk GLM-5.4 route. Removed the unavailable OpenRouter
Step 5 Preview mapping. Creator notes record exact selectors.

The [Together changelog](https://docs.together.ai/docs/changelog) confirms
the serverless retirement of `canopylabs/orpheus-3b-0.1-ft`. That selector
is absent from the catalog's Together mapping. NVIDIA's
[release announcement](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries)
schedules Nemotron 4 Super for early 2027 and Nemotron 3.5 Decision for
mid-December, so neither announcement establishes current availability.

## December 4, 2026 audit

Added the MiniMax M4 API, Qwen4 35B A3B weights and serving IDs,
Ai2's Molmo 3 and MolmoWeb 2 weights, FLUX 3.1 Image and MAI Transcribe 2.5.
Reconciled the native Gemini Omni redirect and added verified Step 5,
DeepSeek Flash, Recraft, Amazon Rerank, and Cohere Embed routes.
Creator notes link the release and serving evidence.

## December 5, 2026 audit

Added MiniCPM5-15B-A2.5B, SOV-Omni-1-Mini and both VisionPsy2 checkpoints.
Added verified Qwen4 routes on OpenRouter and Vercel and Kimi routes on
Together. The [Mistral Crash Dynamics announcement](https://mistral.ai/news/mistral-crash-dynamics/)
describes an early customer preview with weights planned for January 2027.

## December 17, 2026 audit

Rechecked from December 14 at 13:31 UTC, overlapping the December 16 check
by 48 hours. Added Gemini Live, Muse media generation, Cohere Parse,
Tencent Hy Image, ByteDance Seed and Coze Turbo, Perplexity Guardian and
Hydra, TypeSafe Jev, LangChain Raven, Levanto Sage, and the three Sandflow
Dust checkpoints. The creator pages record the verified serving routes and
the Meta Contributor and OpenRouter Flash Next removals.

Checked the OpenAI, Claude Platform, Gemini API, xAI, DeepSeek, Model
Studio, Mistral, OpenRouter, Bedrock, Together, Groq, and Ollama public
sources. Direct requests to some AWS and Alibaba documentation returned
HTTP 403, so the audit also used indexed copies of their official pages.

## December 18, 2026 audit

Rechecked from December 15 at 13:20 UTC. Added the Mistral 5 previews, Muse
Realtime Voice, Eleven Lipsync, EmbeddingGemma for Biomedicine, Granite
Switch 4.2 Preview, and Sabi-Noema-1.5. Verified the Gemini 3.8 Live Cloud
route and the downloadable Hydra 1 Flash checkpoint. Also added Ai2's
MolmoWeb 2 2B weights, Ollama routes for MolmoWeb 2, Nemotron 3.5 Decision
and Clef 2, and Together's Fast and Spot routes for DeepSeek Flash 1214.

Apple published [FLiTo weights](https://huggingface.co/apple/FLiTo/commit/71f2c7acec78052066baf44b5d54f5b305ed76d7).
The image-to-3D checkpoint is outside the catalog's supported output
modalities. Stability's [Signature Models API](https://docs.stability.ai/release-notes)
serves customer-specific fine-tunes through the existing Stable Audio API.
Neither establishes a new cataloged route.

Direct requests to some provider docs were denied. Indexed first-party
pages supplied coverage for Claude Platform, Model Studio, Bedrock, Groq,
and Together.

## December 19, 2026 audit

Rechecked from December 16 at 13:35 UTC. Added Gemini Helium, GPT-Live 1.2,
Seedance 2.6, and verified routes for the updated Doubao Seed Evolving and
DeepSeek Flash 1214 tiers. Added the Glimmer 1.5, INTELLECT-4, Cascade-3,
and Relic weight releases and the missing Vercel Raven 1 route. Added
StepAudio 3's four production selectors and verified Runway and Inworld
serving routes.

Thinking Machines' [Inkling Interaction release](https://thinkingmachines.ai/news/inkling-interaction/)
limits API access to design partners. No public serving selector was found.
Amazon's [Chronos-3-Synth checkpoint](https://huggingface.co/amazon/chronos-3-synth-large)
is a time-series forecaster, a modality outside the catalog schema.
[Together](https://docs.together.ai/docs/changelog) removed Beam 1.0 from
serverless while retaining dedicated deployment. The catalog had no
serverless mapping to remove.

Checked the OpenAI, Claude Platform, Gemini, xAI, DeepSeek, Model Studio,
Mistral, OpenRouter, Bedrock, Together, Groq, and Ollama catalogs. Direct
requests to several hosting docs returned HTTP 403, so the audit used
indexed first-party pages for those sources.

## December 22, 2026 audit

Rechecked from December 19 at 13:48 UTC. Added Claude 5.6, Voxtral 3.1,
Kimi Code K3.2 Flash, SubQ Savant 1.5, hosted Fish Realtime, Inworld and
Deepgram audio, TBC Mischief 2, and verified OpenRouter, AI Gateway, and
Fireworks routes. The creator pages list the exact selectors and sources.

The [GPT-Ada preview](https://deploymentsafety.openai.com/gpt-ada) is
invitation-only and the public documentation gives no callable selector.
Liquid's [DFlash2 checkpoint](https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2)
requires a target model for speculative decoding. OpenRouter's retired
`microsoft/mai-transcribe-1.5` endpoint returned HTTP 404 and had no mapping
in the catalog.
