import json
import tiktoken


def estimate_cost(
    input_tokens: int,
    output_tokens: int,
    price_in: float,
    price_out: float,
) -> float:
    """Estimate USD cost given prices per 1 million tokens."""
    return (input_tokens / 1_000_000) * price_in + (output_tokens / 1_000_000) * price_out


def main() -> None:
    enc = tiktoken.get_encoding("o200k_base")

    texts = {
        "sentence": "Foundation models help teams summarize documents and automate support workflows quickly.",
        "paragraph": (
            "Large language models are trained on vast collections of text, code, and multimodal "
            "examples so they can generalize across tasks with minimal prompting. Instead of "
            "training a separate model from scratch for every workflow, developers can use "
            "retrieval-augmented generation, tool calling, or lightweight fine-tuning to ground "
            "responses in domain data while keeping latency and token budgets predictable."
        ),
        "page": (
            "Enterprise AI Architecture Summary\n\n"
            + (
                "Tokenization splits text into subword units before inference. Structured prompts, "
                "system instructions, retrieved chunks, and output formatting all consume the "
                "context window. Monitoring words-per-token ratios helps engineers catch "
                "localization overhead in non-Latin scripts and verbose JSON payloads. "
            )
            * 22
        ),
        "json_object": json.dumps(
            {
                "ticket_id": "SUP-4092",
                "priority": "high",
                "customer": {"region": "IN", "tier": "enterprise"},
                "tags": ["billing", "webhook", "retry"],
                "summary": "Timeout occurred while delivering invoice payload.",
            },
            indent=2,
        ),
        "tamil_sentence": "தமிழ் மொழியில் எழுதப்பட்ட இந்த வாக்கியம் டோக்கன் எண்ணிக்கையைச் சோதிக்கிறது.",
    }

    rule_of_thumb = 0.75
    print(f"{'Label':<16} {'Words':>6} {'Tokens':>7} {'W/Token':>8} {'vs 0.75':>8} {'<=8k':>5} {'<=128k':>7}")
    print("-" * 65)

    for label, text in texts.items():
        words = len(text.split())
        tokens = len(enc.encode(text))
        w_per_token = words / tokens if tokens else 0.0
        diff = w_per_token - rule_of_thumb
        fits_8k = "YES" if tokens <= 8_000 else "NO"
        fits_128k = "YES" if tokens <= 128_000 else "NO"
        print(
            f"{label:<16} {words:>6} {tokens:>7} {w_per_token:>8.3f} "
            f"{diff:>+8.3f} {fits_8k:>5} {fits_128k:>7}"
        )

    days = 30
    chats_per_day = 1_000
    total_chats = days * chats_per_day
    total_input_tokens = total_chats * 1_500 # 45,000,000
    total_output_tokens = total_chats * 400 # 12,000,000

    gpt_4o_mini_cost = estimate_cost(total_input_tokens, total_output_tokens, 0.15, 0.60)
    gpt_4o_cost = estimate_cost(total_input_tokens, total_output_tokens, 2.50, 10.00)

    print("\nMonthly Bot Cost (30 days, 1,000 chats/day, 1,500 in / 400 out):")
    print(f" Total input tokens : {total_input_tokens:,}")
    print(f" Total output tokens: {total_output_tokens:,}")
    print(f" GPT-4o mini ($0.15 / $0.60 per 1M): ${gpt_4o_mini_cost:.2f}")
    print(f" GPT-4o ($2.50 / $10.00 per 1M): ${gpt_4o_cost:.2f}")

if __name__ == "__main__":
    main()