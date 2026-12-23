import tiktoken
import json

# ==========================================
# TASK 2: TOKENS AND COST
# ==========================================

# Initialize tokenizer
encoding = tiktoken.get_encoding("o200k_base")

# 1. Five different text inputs

texts = {
    "Sentence": "Artificial intelligence is changing the world.",

    "Paragraph": (
        "Artificial intelligence is a powerful technology. "
        "It helps computers learn from data and make decisions. "
        "Machine learning is an important part of AI."
    ),

    "Page": (
        "Artificial intelligence is transforming industries. "
        "Machine learning helps computers recognize patterns. "
        "Natural language processing allows machines to understand text. "
        "AI is widely used in healthcare, education, and business. "
    ) * 10,

    "JSON": json.dumps({
        "name": "John",
        "age": 25,
        "course": "Artificial Intelligence",
        "skills": ["Python", "Machine Learning"]
    }),

    "Code": (
        "def greet(name):\n"
        "    return 'Hello ' + name\n"
        "print(greet('John'))"
    )
}

print("========== TOKEN ANALYSIS ==========")

# 2. Token count and words per token

for name, text in texts.items():

    words = len(text.split())
    tokens = len(encoding.encode(text))

    ratio = words / tokens if tokens else 0

    print(f"\n{name}")
    print(f"Words: {words}")
    print(f"Tokens: {tokens}")
    print(f"Words per Token: {ratio:.2f}")
    print(f"Difference from 0.75: {ratio - 0.75:+.2f}")

    # 3. Context window check
    print(f"Fits 8K Window: {tokens <= 8192}")
    print(f"Fits 128K Window: {tokens <= 131072}")


# ==========================================
# 4. TOKEN COST FUNCTION
# ==========================================

def estimate_cost(input_tokens, output_tokens, price_in, price_out):

    input_cost = (input_tokens / 1_000_000) * price_in

    output_cost = (output_tokens / 1_000_000) * price_out

    return input_cost + output_cost


# GPT-4.1 mini pricing per million tokens
price_in = 0.40
price_out = 1.60

print("\n========== COST ESTIMATION ==========")

# Estimate cost for one chat
cost_per_chat = estimate_cost(
    1500,
    400,
    price_in,
    price_out
)

print(f"Cost per Chat: ${cost_per_chat:.6f}")

# Monthly estimation
chats_per_day = 1000
days = 30

daily_cost = cost_per_chat * chats_per_day
monthly_cost = daily_cost * days

print(f"Daily Cost: ${daily_cost:.2f}")
print(f"Monthly Cost: ${monthly_cost:.2f}")


# ==========================================
# 5. BONUS CHALLENGE
# ==========================================

print("\n========== BONUS CHALLENGE ==========")

sentence = "Artificial intelligence is changing the world."

tokenizer1 = tiktoken.get_encoding("cl100k_base")

tokenizer2 = tiktoken.get_encoding("o200k_base")

tokens1 = tokenizer1.encode(sentence)
tokens2 = tokenizer2.encode(sentence)

print("Sentence:", sentence)

print("\nTokenizer 1: cl100k_base")
print("Token Count:", len(tokens1))
print("Token IDs:", tokens1)

print("\nTokenizer 2: o200k_base")
print("Token Count:", len(tokens2))
print("Token IDs:", tokens2)
print("\nTokenization Difference:")
print(abs(len(tokens1) - len(tokens2)))