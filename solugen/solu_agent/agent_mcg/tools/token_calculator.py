try:
    import tiktoken
    TIKTOKEN_AVAILABLE = True
except ImportError:
    TIKTOKEN_AVAILABLE = False

_encoder = None

def get_encoder():
    global _encoder
    if _encoder is None and TIKTOKEN_AVAILABLE:
        try:
            _encoder = tiktoken.get_encoding("cl100k_base")  # GPT-4/Claude encoding
        except Exception:
            pass
    return _encoder

def estimate_tokens(text: str) -> int:
    encoder = get_encoder()
    if encoder:
        try:
            return len(encoder.encode(text))
        except Exception:
            pass
    return len(text) // 4

def calculate_token_percentage(prompt: str, max_tokens: int = 200000) -> dict:
    token_count = estimate_tokens(prompt)
    percentage = (token_count / max_tokens) * 100
    
    if percentage < 50:
        status = "healthy"
    elif percentage < 70:
        status = "moderate"
    elif percentage < 90:
        status = "high"
    else:
        status = "critical"
    
    return {
        "token_count": token_count,
        "max_tokens": max_tokens,
        "percentage": round(percentage, 1),
        "status": status,
        "remaining": max_tokens - token_count,
        "method": "tiktoken" if TIKTOKEN_AVAILABLE and get_encoder() else "estimate"
    }


def get_token_warning(percentage: float) -> str:
    if percentage >= 90:
        return "🔴 Critical (危险)"
    elif percentage >= 70:
        return "🟠 High (高)"
    elif percentage >= 50:
        return "🟡 Moderate (中等)"
    else:
        return "🟢 Healthy (健康)"


def format_token_info(token_info: dict) -> str:
    percentage = token_info["percentage"]
    warning = get_token_warning(percentage)
    
    return f"{percentage}% ({token_info['token_count']:,}/{token_info['max_tokens']:,} tokens) - {warning}"
