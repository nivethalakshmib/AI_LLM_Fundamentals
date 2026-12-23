import csv
import time
from google import genai

MODEL_ID = "gemini-3.5-flash-lite"
SAMPLE_TEXT = (
    "On December 12, 2026, Acme Logistics reported a 14% drop in delivery delays "
    "after deploying route-optimization software in Chennai. Customer Nivetha Lakshmi "
    "requested a refund for invoice INV-8841 due to a damaged parcel."
)

TASKS = [
    (
        "Summarisation",
        f"Summarize this text in one concise sentence:\n{SAMPLE_TEXT}",
    ),
    (
        "Classification",
        f"Classify the sentiment and primary department (Billing, Operations, Legal) "
        f"as 'Sentiment | Department':\n{SAMPLE_TEXT}",
    ),
    (
        "Extraction",
        f"Extract date, company, metric, customer_name, and invoice_id as JSON:\n{SAMPLE_TEXT}",
    ),
    (
        "Translation",
        f"Translate the following text into Tamil:\n{SAMPLE_TEXT}",
    ),
    (
        "Code Generation",
        "Write a Python function `parse_invoice(text: str) -> str | None` using regex "
        "that returns an `INV-XXXX` code or `None`.",
    ),
]


def main() -> None:
    client = genai.Client()
    rows = []

    for task, prompt in TASKS:
        start = time.perf_counter()
        resp = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )
        elapsed_s = time.perf_counter() - start

        usage = resp.usage_metadata
        in_tok = getattr(usage, "prompt_token_count", None)
        out_tok = getattr(usage, "candidates_token_count", None)
        total_tok = getattr(usage, "total_token_count", None)

        rows.append(
            {
                "Task": task,
                "Prompt": prompt.replace("\n", " "),
                "Answer": (resp.text or "").strip().replace("\n", " "),
                "Rating": "",  # Fill 1-5 after manual review
                "Tokens": f"in={in_tok}, out={out_tok}, total={total_tok}",
                "Time": f"{elapsed_s:.2f}s",
            }
        )

    out_csv = "capabilities_lab_results.csv"
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["Task", "Prompt", "Answer", "Rating", "Tokens", "Time"]
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved {len(rows)} rows to {out_csv}")
    for r in rows:
        print(f"[{r['Task']}] {r['Time']} | {r['Tokens']} | {r['Answer'][:90]}")

if __name__ == "__main__":
    main()