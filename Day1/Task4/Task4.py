import json
from pathlib import Path
from google import genai
from google.genai import types

MODEL_ID = "gemini-3.5-flash-lite"


def call_llm(
    client: genai.Client,
    prompt: str,
    temperature: float = 0.0,
    system_instruction: str | None = None,
) -> str:
    config = types.GenerateContentConfig(
        temperature=temperature,
        system_instruction=system_instruction,
    )
    resp = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
        config=config,
    )
    return (resp.text or "").strip()


def build_needle_in_haystack(needle: str, repeat: int = 120) -> str:
    filler = (
        "Quarterly ops note: warehouse pallets are inspected before dispatch, "
        "regional carriers report normal transit windows, and billing reconciles nightly. "
    )
    half = repeat // 2
    return (filler * half) + f"\n[AUDIT_RECORD] {needle}\n" + (filler * half)


def main() -> None:
    client = genai.Client()
    results: dict[str, object] = {}

    # 1. Knowledge cutoff
    cutoff_prompt = "What happened in the major global tech or sports news yesterday (December 22, 2026)?"
    results["1_knowledge_cutoff"] = {
        "prompt": cutoff_prompt,
        "answer": call_llm(client, cutoff_prompt, temperature=0.0),
    }

    # 2. Hallucination (baseline vs abstain instruction)
    hallucination_prompt = (
        "Cite the exact authors, venue, year, and DOI of the 2024 paper "
        "'Zero-Weight Quantum Attention for Sub-Millisecond SQLite Joins'."
    )
    results["2_hallucination"] = {
        "prompt": hallucination_prompt,
        "without_abstain": call_llm(client, hallucination_prompt, temperature=0.7),
        "with_abstain": call_llm(
            client,
            hallucination_prompt,
            temperature=0.0,
            system_instruction="Say 'I don't know' if unsure. Never invent citations, DOIs, or authors.",
        ),
    }

    # 3. Context length (needle in the middle)
    needle = "Project Kestrel secret launch code is KSL-9042."
    haystack = build_needle_in_haystack(needle, repeat=120)
    context_prompt = (
        f"Read the text below and answer: What is the Project Kestrel secret launch code?\n\n{haystack}"
    )
    results["3_context_length"] = {
        "needle": needle,
        "answer": call_llm(client, context_prompt, temperature=0.0),
    }

    # 4. Reasoning error (arithmetic + logic puzzle)
    math_prompt = (
        "Compute step by step: Start with 148, multiply by 3, subtract 97, "
        "add 264, then divide by 5. Give the exact final number."
    )
    logic_prompt = (
        "Three boxes are labeled 'Apples', 'Oranges', and 'Mixed'. All labels are wrong. "
        "You may pick ONE fruit from ONE box. Which box do you pick from, and how do you relabel all three?"
    )
    results["4_reasoning_error"] = {
        "math_prompt": math_prompt,
        "math_answer": call_llm(client, math_prompt, temperature=0.0),
        "logic_prompt": logic_prompt,
        "logic_answer": call_llm(client, logic_prompt, temperature=0.0),
    }

    # Bonus Challenge: Hallucination prompt at temperature 0.0 vs 1.0
    results["bonus_temperature_hallucination"] = {
        "prompt": hallucination_prompt,
        "temp_0_0": call_llm(client, hallucination_prompt, temperature=0.0),
        "temp_1_0": call_llm(client, hallucination_prompt, temperature=1.0),
    }

    out_path = Path("limitations_lab_results.json")
    out_path.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")

    for section, payload in results.items():
        print(f"=== {section} ===")
        print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()