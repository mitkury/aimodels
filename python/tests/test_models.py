"""
Basic tests for the aimodels package (Python).

These tests are intended to run against the local source in this repository,
not any globally installed `aimodels` package. We explicitly add the `src`
directory to `sys.path` so that `import aimodels` resolves to the local code.
"""

from pathlib import Path
import sys
import importlib.util

# Ensure local src/aimodels is imported instead of any globally installed package
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
PKG_ROOT = SRC / "aimodels"

# Manually load the local aimodels package and register it in sys.modules
spec = importlib.util.spec_from_file_location("aimodels", PKG_ROOT / "__init__.py")
assert spec is not None and spec.loader is not None
aimodels = importlib.util.module_from_spec(spec)
sys.modules["aimodels"] = aimodels
spec.loader.exec_module(aimodels)  # type: ignore[assignment]

models = aimodels.models
__version__ = aimodels.__version__


def test_version():
    assert __version__ != "unknown"


def test_public_api_presence():
    # Core utilities present
    assert hasattr(models, "id")
    assert hasattr(models, "fromProvider")
    assert hasattr(models, "fromCreator")
    assert hasattr(models, "withMinContext")
    assert hasattr(models, "can")
    assert hasattr(models, "providers")

    # Fluent capability API
    for method in [
        "canChat",
        "canRead",
        "canWrite",
        "canReason",
        "canSee",
        "canGenerateImages",
        "canHear",
        "canSpeak",
        "canOutputJSON",
        "canCallFunctions",
        "canGenerateEmbeddings",
    ]:
        assert hasattr(models, method)


def test_can_find_chat_models():
    chat_models = models.canChat()
    assert len(chat_models) > 0
    assert all(m.canChat() for m in chat_models)


def test_can_find_multimodal_models():
    multimodal = models.canChat().canSee()
    assert len(multimodal) > 0
    assert all(m.canChat() and m.canSee() for m in multimodal)

    pythonic = models.can_chat().can_see()
    assert [m.id for m in pythonic] == [m.id for m in multimodal]


def test_from_provider():
    openai_models = models.fromProvider("openai")
    assert len(openai_models) > 0
    assert all("openai" in m.providers for m in openai_models)


def test_with_min_context():
    big = models.withMinContext(32768)
    assert len(big) > 0
    assert all((m.context.total or 0) >= 32768 for m in big)


def test_find_specific_model():
    gpt51 = models.id("gpt-5.1")
    assert gpt51 is not None
    assert gpt51.id == "gpt-5.1"
    assert "openai" in gpt51.providers


def test_provider_specific_model_ids():
    model = models.id("gpt-5.1")
    assert model is not None
    assert models.from_provider_id("openrouter", {}.get("model")) is None
    assert model.id_for("openai") == "gpt-5.1"
    assert model.id_for("openrouter") == "openai/gpt-5.1"
    assert models.resolve_model_id_for_provider("gpt-5.1", "openrouter") == "openai/gpt-5.1"
    assert models.from_provider_id("openrouter", "openai/gpt-5.1") is model
    assert model.id_for("anthropic") is None
    assert models.id("gpt-realtime-2.1").id_for("openrouter") is None
    assert (
        models.id("claude-sonnet-4-5-20250929").id_for("openrouter")
        == "anthropic/claude-sonnet-4.5"
    )
    assert models.id("gemini-2.5-pro-preview-06-05").id_for("openrouter") is None
    assert models.id("k3.2-flash").id_for("kimi") == "kimi-k3.2-flash"
    assert (
        models.id("lyria-3-pro-preview").id_for("openrouter")
        == "google/lyria-3-pro-preview"
    )


def test_inkling_after_together_serverless_retirement():
    model = models.id("thinkingmachines/Inkling")
    assert model is not None
    assert model.creatorId == "thinkingmachines"
    assert model.id_for("thinkingmachines") == "thinkingmachines/Inkling"
    assert model.id_for("together") is None
    assert models.from_provider_id("together", "thinkingmachines/inkling") is None


def test_recent_provider_specific_model_ids():
    inkling = models.id("thinkingmachines/Inkling-Small")
    assert inkling is not None
    assert inkling.id_for("openrouter") is None

    expected = {
        ("meta-models/Muse-Glimmer-30B", "openrouter"): "meta/muse-glimmer-30b",
        (
            "nvidia/nemotron-3.5-lightning-30b-a3b",
            "openrouter",
        ): "nvidia/nemotron-3.5-lightning",
        ("Qwen/Qwen3.8-2.4T-A95B", "openrouter"): "qwen/qwen3.8-2.4t-a95b",
        (
            "thinkingmachines/Inkling-Small:batch",
            "openrouter",
        ): "thinkingmachines/inkling-small:batch",
        ("grok-4.6", "openrouter"): "x-ai/grok-4.6",
        ("muse-spark-1.2", "meta"): "muse-spark-1.2",
        ("claude-opus-5", "bedrock"): "anthropic.claude-opus-5",
    }

    for (model_id, provider_id), provider_model_id in expected.items():
        model = models.id(model_id)
        assert model is not None
        assert model.id_for(provider_id) == provider_model_id


def test_package_exposes_one_catalog_instance():
    from aimodels.models import models as module_models

    assert models is module_models


def test_creator_ids_are_preserved():
    creator = models.get_creator("openai")
    assert creator is not None
    assert creator["id"] == "openai"
    assert any(org["id"] == "openai" for org in models.orgs)


def test_providers_api_and_data():
    provs = models.providers
    assert isinstance(provs, list)
    assert len(provs) > 0
    # Known providers
    ids = {p.id for p in provs}
    assert {"openai", "anthropic", "google"} & ids

    # Individual provider fetch
    openai = models.getProvider("openai")
    assert openai is not None
    assert openai.apiUrl is not None
    assert all(isinstance(provider.pricing, dict) for provider in provs)

    providers_for_model = models.getProvidersForModel("gpt-5.1")
    assert {provider.id for provider in providers_for_model} >= {"openai", "openrouter"}


def test_capability_method_equivalence():
    cases = [
        ("canChat", "chat"),
        ("canReason", "reason"),
        ("canSee", "img-in"),
        ("canGenerateImages", "img-out"),
        ("canHear", "audio-in"),
        ("canSpeak", "audio-out"),
        ("canOutputJSON", "json-out"),
        ("canCallFunctions", "fn-out"),
        ("canGenerateEmbeddings", "vec-out"),
    ]
    for method, cap in cases:
        fluent = getattr(models, method)()
        direct = models.can(cap)
        assert len(fluent) == len(direct)


def test_extended_model_identity_metadata():
    video = models.id("grok-imagine-video-1.5")
    assert video is not None
    assert video.released_at == "2026-06-16"

    thinking = models.id("kimi-k2-thinking")
    assert thinking is not None
    assert thinking.aliases is None

    kimi_k2 = models.id("kimi-k2")
    assert kimi_k2 is not None
    assert kimi_k2.id == "kimi-k2-0905-preview"


def test_aliases_are_unambiguous():
    owners = {}
    for model in models:
        for alias in model.aliases or []:
            assert alias not in owners, (
                f"alias {alias!r} is shared by {owners[alias]!r} and {model.id!r}"
            )
            owners[alias] = model.id


def test_september_catalog_canonical_ids():
    ids = [
        "gpt-6-astra",
        "gpt-image-2.5-sunburst",
        "gpt-image-2.5-flare",
        "claude-fable-5-1",
        "claude-mythos-5-1",
        "gemini-3.8-flash",
        "gemini-3.5-transcribe",
        "gemini-3.5-transcribe-live",
        "gemini-omni-1.1-flash",
        "lyria-3.5",
        "muse-spark-1.3",
        "muse-image-1.0",
        "muse-voice-transcribe-1.0",
        "qwen3.8-max",
        "qwen3.8-max-0902",
        "qwen3.8-flash",
        "Qwen/Qwen3.8-27B",
        "Qwen/Qwen3.8-Flash-Next",
        "deepseek-v4-flash-vision-exp",
        "glm-5.3",
        "glm-5.3-flash",
        "hy4-preview",
        "parse-v5.0",
        "CohereLabs/North-Micro-Vision-Instruct",
        "MiniMax-H3-Max",
        "grok-imagine-image-2.0",
        "mistral-ocr-4-1",
        "stepaudio-2.5-chat",
        "stepaudio-2.5-realtime",
        "stepaudio-2.5-tts",
        "stepaudio-2.5-asr",
    ]
    for model_id in ids:
        assert models.id(model_id).id == model_id


def test_september_provider_mappings():
    cases = [
        ["gpt-6-astra", "openrouter", "openai/gpt-6-astra"],
        ["claude-fable-5-1", "openrouter", "anthropic/claude-fable-5.1"],
        ["gemini-3.8-flash", "openrouter", "google/gemini-3.8-flash"],
        ["muse-spark-1.3", "meta", "muse-spark-1.3"],
        ["muse-spark-1.3", "openrouter", "meta/muse-spark-1.3"],
        ["Qwen/Qwen3.8-27B", "openrouter", "qwen/qwen3.8-27b"],
        ["qwen3.8-max-0902", "openrouter", "qwen/qwen3.8-max-0902"],
        ["qwen3.8-flash", "qwen", "qwen3.8-flash"],
        ["deepseek-v4-flash-vision-exp", "tencent", "deepseek/deepseek-v4-flash-vision-exp"],
        ["glm-5.3", "openrouter", "z-ai/glm-5.3"],
        ["glm-5.3-flash", "tencent", "glm-5.3-flash"],
        ["parse-v5.0", "cohere", "parse-v5.0"]
    ]
    for model_id, provider, provider_model_id in cases:
        model = models.id(model_id)
        assert model.id_for(provider) == provider_model_id
        assert models.from_provider_id(provider, provider_model_id) is model


def test_september_unverified_provider_availability():
    cases = [
        ["Qwen/Qwen3.8-27B", "qwen"],
        ["Qwen/Qwen3.8-2.4T-A95B", "qwen"],
        ["Qwen/Qwen3.8-Flash-Next", "qwen"],
        ["Qwen/Qwen3.8-Flash-Next", "openrouter"],
        ["CohereLabs/North-Micro-Vision-Instruct", "cohere"],
        ["meta-models/Muse-Glimmer-30B", "meta"],
        ["claude-mythos-5-1", "openrouter"],
        ["hy4-preview", "openrouter"],
        ["qwen3.8-max-preview", "openrouter"],
        ["gpt-image-2.5-sunburst", "openrouter"],
        ["gemini-3.5-transcribe", "openrouter"]
    ]
    for model_id, provider in cases:
        assert models.id(model_id).id_for(provider) is None


def test_september_context_units_and_limits():
    cases = [
        ["gpt-6-astra", "token", 1050000, 128000],
        ["gemini-3.8-flash", "token", 1048576, 65536],
        ["deepseek-v4-flash-vision-exp", "token", 1000000, 384000],
        ["glm-5.3-flash", "token", 1000000, 128000],
        ["hy4-preview", "token", 1048576, 65536],
        ["gemini-3.5-transcribe", "audio-in", 3600, None],
        ["gemini-3.5-transcribe-live", "audio-in", None, None],
        ["stepaudio-2.5-tts", "character", 1000, None],
        ["CohereLabs/North-Micro-Vision-Instruct", "token", 8192, None],
        ["Qwen/Qwen3.8-Flash-Next", "token", 262144, None]
    ]
    for model_id, unit, total, max_output in cases:
        context = models.id(model_id).context
        assert (context.type, context.total, context.max_output) == (
            unit, total, max_output
        )


def test_september_licenses():
    cases = [
        ["glm-5.3", "glm-5.3"],
        ["glm-5.3-flash", "mit"],
        ["Qwen/Qwen3.8-27B", "apache-2.0"],
        ["Qwen/Qwen3.8-Flash-Next", "qwen-community-1.0"],
        ["muse-spark-1.3", "proprietary"]
    ]
    for model_id, license_id in cases:
        assert models.id(model_id).license == license_id


def test_september_aliases():
    cases = [
        ["gpt-image-2.5-sunburst-2026-09-08", "gpt-image-2.5-sunburst"],
        ["gpt-image-2.5-flare-2026-09-08", "gpt-image-2.5-flare"],
        ["mistral-ocr-latest", "mistral-ocr-4-1"],
        ["kimi-k2.7-code-highspeed", "kimi-k2.7-code"]
    ]
    for alias, model_id in cases:
        assert models.id(alias).id == model_id
        assert not any(model.id == alias for model in models)


def test_september_capability_boundaries():
    assert not models.id("muse-spark-1.3").canHear()
    assert not models.id("glm-5.3").canSee()
    assert models.id("glm-5.3-flash").canSee()
    assert models.id("deepseek-v4-flash-vision-exp").canSee()
    for model_id in ["parse-v5.0", "mistral-ocr-4-1"]:
        assert not models.id(model_id).canChat()
        assert not models.id(model_id).canCallFunctions()
    assert not models.id("parse-v5.0").canOutputJSON()
    assert models.id("mistral-ocr-4-1").canOutputJSON()


def test_september_release_date_evidence():
    assert models.id("gpt-6-astra").released_at == "2026-09-03"
    assert models.id("claude-mythos-5-1").released_at == "2026-09-01"
    assert models.id("mistral-ocr-4-1").released_at == "2026-07-16"
    assert models.id("qwen3.8-max-0902").released_at is None
    assert models.id("Qwen/Qwen3.8-Flash-Next").released_at is None


def test_september_16_native_model_identity():
    cases = [
        ("gemini-3.8-live", "google", "2026-09-15"),
        ("gemini-3.8-live-extended-thinking", "google", "2026-09-15"),
        ("gpt-live-1", "openai", "2026-09-10"),
        ("deepseek-flash", "deepseek", "2026-09-10"),
        ("north-small-translate-1-0", "cohere", "2026-09-09"),
    ]
    for model_id, provider, date in cases:
        model = models.id(model_id)
        assert model.id == model_id
        assert model.id_for(provider) == model_id
        assert model.released_at == date
        assert models.from_provider_id(provider, model_id) is model


def test_gemini_38_live_capability_boundaries():
    for model_id in ["gemini-3.8-live", "gemini-3.8-live-extended-thinking"]:
        model = models.id(model_id)
        assert (model.context.type, model.context.total, model.context.max_output) == (
            "token", 131072, 65536
        )
        assert model.can("chat", "audio-in", "audio-out", "img-in", "video-in", "fn-out", "reason")
        assert not model.canOutputJSON()
        assert model.id_for("openrouter") is None
        assert model.aliases is None
    assert models.id("gemini-3.8-flash").context.total == 1048576


def test_gemini_live_on_google_and_vercel():
    for model_id in ("gemini-live-1", "gemini-live-duplex-1"):
        model = models.id(model_id)
        assert model.can("audio-in", "audio-out", "video-in", "fn-out")
        assert model.can("txt-in") == (model_id == "gemini-live-1")
        assert model.id_for("google") == model_id
        gateway_id = f"google/{model_id}"
        assert model.id_for("vercel-ai-gateway") == gateway_id
        assert models.from_provider_id("vercel-ai-gateway", gateway_id) is model


def test_gpt_live_does_not_inherit_backend_metadata():
    model = models.id("gpt-live-1")
    assert model.can("chat", "audio-in", "audio-out", "fn-out")
    assert not model.canReason()
    assert not model.canSee()
    assert not model.canOutputJSON()
    assert (model.context.type, model.context.total, model.context.max_output) == (
        "token", None, None
    )
    assert model.id_for("openrouter") is None


def test_deepseek_41_native_selector_and_historical_records():
    model = models.id("deepseek-flash")
    assert model.name == "DeepSeek V4.1 Flash"
    assert model.license == "mit"
    assert model.can("img-in", "fn-out", "json-out", "reason")
    assert (model.context.type, model.context.total, model.context.max_output) == (
        "token", 1048576, 393216
    )
    assert model.id_for("openrouter") == "deepseek/deepseek-v4.1-flash"
    assert models.from_provider_id("openrouter", "deepseek/deepseek-v4.1-flash") is model
    for model_id in ["deepseek-v4-flash", "deepseek-v4-flash-vision-exp"]:
        assert models.id(model_id).id == model_id
        assert models.id(model_id).id_for("deepseek") is None
        assert models.from_provider_id("deepseek", model_id) is None
    assert models.id("deepseek-v4-pro").id_for("deepseek") == "deepseek-v4-pro"
    assert models.id("deepseek-v4-flash-vision-exp").id_for("openrouter") == (
        "deepseek/deepseek-v4-flash-vision-exp"
    )


def test_north_small_translate_is_not_general_chat():
    model = models.id("north-small-translate-1-0")
    assert model.license == "cc-by-nc-4.0"
    assert model.capabilities == ["txt-in", "txt-out"]
    assert (model.context.type, model.context.total, model.context.max_output) == (
        "token", 16384, None
    )
    assert model.id_for("openrouter") is None


def test_november_catalog_refresh():
    for model_id in [
        "gpt-6.1-terra",
        "gpt-6.1-sol",
        "gpt-6-sol",
        "gpt-6-luna",
        "claude-opus-5-5",
        "claude-sonnet-5-5",
        "claude-haiku-5-5",
        "gemini-nano-banana-2.1",
        "gemini-3.8-flash-tts",
        "gemini-3.8-flash-lite-tts",
        "google/embeddinggemma-2",
        "muse-wonder-1.0",
        "meta-models/Muse-Spark-Open-816B-A42B",
        "qwen3.8-omni-flash",
        "qwen-audio-3.1-realtime-plus",
        "embed-v5.0-pro",
        "embed-v5.0-fast",
        "rerank-v5.0-pro",
        "rerank-v5.0-fast",
        "MiniMax-M3.1-Flash",
        "mistral-large-4",
        "nvidia/nemotron-3.5-super-vl-120b-a12b",
        "nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB",
        "nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16",
        "mimo-v2.6-pro",
        "mimo-v2.6-flash",
        "mimo-v2.6-pro-ultraspeed",
        "grok-4.7",
        "grok-voice-3.0",
        "grok-voice-transcribe-2.0",
        "amazon.nova-2-5-sonic",
        "step-5-preview",
        "kimi-k3.1-pro",
        "glm-5.3-flashx"
    ]:
        model = models.id(model_id)
        assert model is not None
        assert model.id == model_id


def test_november_provider_routes():
    for model_id, provider, route in [
        ["claude-fable-5-2", "openrouter", "anthropic/claude-fable-5.2"],
        ["LongCat-2.5", "meituan", "LongCat-2.5"],
        ["openbmb/MiniCPM5-2B", "ollama", "openbmb/minicpm5-2b"],
        ["gpt-6.1-terra", "openrouter", "openai/gpt-6.1-terra"],
        ["gpt-6.1-sol", "openrouter", "openai/gpt-6.1-sol"],
        ["gpt-6-sol", "openrouter", "openai/gpt-6-sol"],
        ["gpt-6-luna", "openrouter", "openai/gpt-6-luna"],
        ["claude-opus-5-5", "openrouter", "anthropic/claude-opus-5.5"],
        ["claude-sonnet-5-5", "openrouter", "anthropic/claude-sonnet-5.5"],
        ["claude-haiku-5-5", "openrouter", "anthropic/claude-haiku-5.5"],
        ["gemini-4-argon", "openrouter", "google/gemini-4-argon"],
        ["gemini-nano-banana-2.1", "openrouter", "google/gemini-nano-banana-2.1"],
        ["muse-wonder-1.0", "openrouter", "meta/muse-wonder"],
        ["meta-models/Muse-Spark-Open-816B-A42B", "openrouter", "meta/muse-spark-open"],
        ["qwen3.8-omni-flash", "openrouter", "qwen/qwen3.8-omni-flash"],
        ["MiniMax-M3.1-Flash", "openrouter", "minimax/minimax-m3.1-flash"],
        ["mistral-large-4", "openrouter", "mistralai/mistral-large-4-0"],
        ["nvidia/nemotron-3.5-super-vl-120b-a12b", "openrouter", "nvidia/nemotron-3.5-super-vl"],
        ["mimo-v2.6-pro", "openrouter", "xiaomi/mimo-v2.6-pro"],
        ["mimo-v2.6-flash", "openrouter", "xiaomi/mimo-v2.6-flash"],
        ["mimo-v2.6-pro-ultraspeed", "openrouter", "xiaomi/mimo-v2.6-pro-ultraspeed"],
        ["grok-4.7", "openrouter", "x-ai/grok-4.7"],
        ["step-5", "openrouter", "stepfun/step-5"],
        ["kimi-k3.1-pro", "openrouter", "moonshotai/kimi-k3.1-pro"],
        ["glm-5.3-flashx", "openrouter", "z-ai/glm-5.3-flashx"],
        ["claude-opus-5-5", "bedrock", "anthropic.claude-opus-5-5"],
        ["claude-sonnet-5-5", "bedrock", "anthropic.claude-sonnet-5-5"],
        ["claude-haiku-5-5", "bedrock", "anthropic.claude-haiku-5-5"]
    ]:
        model = models.id(model_id)
        assert model is not None
        assert model.id_for(provider) == route
        assert models.from_provider_id(provider, route) is model


def test_november_unavailable_native_models():
    for model_id, provider in [
        ["claude-mythos-5-2", "openrouter"],
        ["XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B", "xiaomi"],
        ["google/embeddinggemma-2", "google"],
        ["meta-models/Muse-Spark-Open-816B-A42B", "meta"],
        ["nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB", "nvidia"],
        ["nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16", "nvidia"],
        ["mimo-v2.5-pro", "xiaomi"],
        ["mimo-v2.5", "xiaomi"]
    ]:
        model = models.id(model_id)
        assert model is not None
        assert model.id_for(provider) is None


def test_november_context_limits():
    for model_id, total, max_output in [
        ["gpt-6.1-terra", 1050000, 128000],
        ["claude-haiku-5-5", 1000000, 128000],
        ["gemini-3.8-flash-tts", 8192, 16384],
        ["gemini-nano-banana-2.1", 131072, 32768],
        ["qwen-audio-3.1-realtime-plus", 262144, 16384],
        ["step-5-preview", 1000000, 64000],
        ["kimi-k3.1-pro", 1048576, 1048576],
        ["amazon.nova-2-5-sonic", 256000, 64000],
        ["nvidia/nemotron-3.5-super-vl-120b-a12b", 262144, None]
    ]:
        context = models.id(model_id).context
        assert context.type == "token"
        assert context.total == total
        assert context.max_output == max_output


def test_november_aliases_licenses_and_modalities():
    assert models.id("grok-voice-latest") is models.id("grok-voice-3.0")
    assert models.id("grok-voice-3.0").released_at == "2026-10-14"
    assert models.id("grok-voice-think-fast-2.0") is not None
    assert models.id("kimi-k3.1-pro-highspeed") is models.id("kimi-k3.1-pro")
    assert models.id("mistral-large-4-0") is models.id("mistral-large-4")
    assert models.id("kimi-k3.1-pro").releasedAt is None
    assert models.id("gpt-6.1-terra").releasedAt == "2026-10-26"
    assert models.id("muse-wonder-1.0").license == "proprietary"
    assert models.id("meta-models/Muse-Spark-Open-816B-A42B").license == "muse-model"
    assert models.id("mistral-large-4").license == "mistral-ecosystem"
    assert models.id("MiniMax-M3.1-Flash").license == "minimax-community"
    assert models.id("step-5-preview").license == "stepfun-model-1.0"
    assert models.id("kimi-k3.1-pro").license == "kimi-k3.1-pro"
    assert models.id("qwen3.8-omni-flash").canHear()
    assert not models.id("qwen3.8-omni-flash").canSpeak()
    assert models.id("gemini-3.8-flash-tts").canSpeak()
    assert not models.id("gemini-3.8-flash-tts").canChat()
    assert models.id("google/embeddinggemma-2").context.dimensions == 768
    assert models.id("embed-v5.0-fast").context.dimensions == 2048


def test_pythonic_filters_chain_from_any_collection():
    compatible = models.from_provider("openrouter").from_creator("openai").with_min_context(32768)
    assert compatible.can_chat() == models.fromProvider("openrouter").fromCreator("openai").withMinContext(32768).canChat()
    assert compatible.id("gpt-6.2-sol") is models.id("gpt-6.2-sol")


def test_catalog_directories_include_entries_without_models():
    assert {p.id for p in models.providers} == set(models.providers_data)
    assert {o["id"] for o in models.organizations} == set(models.orgs_data)
    assert models.orgs == models.organizations
    assert {p.id for p in models.active_providers} == {pid for m in models for pid in m.providerIds}
    assert {o["id"] for o in models.creators} == {m.creatorId for m in models}
    subset = models.from_creator("google")
    assert {o["id"] for o in subset.creators} == {"google"}
    assert subset.active_providers == subset.providers


def test_variants_inherit_metadata_without_inheriting_override_records(tmp_path, monkeypatch):
    import json

    for store in ("model_sources", "providers_data", "orgs_data"):
        monkeypatch.setattr(aimodels.AIModels, store, {})
    monkeypatch.setattr(aimodels.AIModels, "_data_root", lambda self: tmp_path)
    (tmp_path / "models").mkdir()
    (tmp_path / "providers").mkdir()
    (tmp_path / "orgs.json").write_text("{}")
    records = [
        {"id": "base", "name": "Base", "capabilities": ["chat"], "context": {"type": "token"}},
        {"id": "snapshot", "extends": "base", "overrides": {
            "aliases": ["snapshot-latest"], "releasedAt": "2026-01-20", "name": "Snapshot"
        }},
        {"id": "variant", "extends": "snapshot"},
    ]
    (tmp_path / "models/sample-models.json").write_text(json.dumps({"creator": "sample", "models": records}))
    catalog = aimodels.AIModels()
    variant = catalog.id("variant")
    assert variant.name == "Snapshot"
    assert variant.aliases is None
    assert variant.released_at is None
    assert variant.overrides is None
