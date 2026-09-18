"""Optional Hugging Face model loading utilities."""


def load_causal_lm(model_name: str):
    """Load a tokenizer/model only when the optional ML dependencies are installed."""
    try:
        from transformers import AutoModelForCausalLM, AutoTokenizer
    except ImportError as exc:  # pragma: no cover - environment-dependent
        raise RuntimeError('Install training dependencies with: pip install -e ".[ml]"') from exc
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    tokenizer.pad_token = tokenizer.pad_token or tokenizer.eos_token
    return AutoModelForCausalLM.from_pretrained(model_name), tokenizer
