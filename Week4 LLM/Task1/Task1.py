from pathlib import Path

SUBMISSION_MD = """
| Model family | Owner | Open or closed weights | Context window | Strengths | Typical use |
| :--- | :--- | :--- | :--- | :--- | :--- |
| GPT | OpenAI | Closed weights | Varies by release (128K-1M+ tokens) | Reasoning, coding, tool use | Assistants, coding, enterprise apps |
| Claude | Anthropic | Closed weights | Varies by release (200K+ tokens) | Writing, instruction following, coding | Support agents, analysis, review |
| Llama | Meta | Open weights (custom license) | Varies by release (128K-1M+ tokens) | Self-hosting, fine-tuning, privacy | On-premise & regulated pipelines |
| Gemini | Google | Closed weights (Gemma open siblings) | Varies by release (1M-2M+ tokens) | Native multimodality, huge context | Multimodal & doc-heavy workflows |

1. Pre-trained on massive text means learning language and world patterns from large corpora via next-token prediction.
2. A foundation model is a broad base model built to adapt to many downstream tasks.
3. It reduces the need for labeled datasets through prompting, RAG, or light fine-tuning.
4. Modern releases often span text, code, images, audio, and video.
5. Pre-training creates the general capability; adaptation tailors it to a product.

- Summarization and structured extraction
- Zero-shot/few-shot classification and routing
- Translation and localization
- Drafting and code/query generation
- Retrieval-augmented question answering (RAG)

- **Customer-support bot (Claude / GPT):** Managed API reliability, strong instruction following, and mature tool/function calling.
- **Private on-premise document tool (Llama):** Open weights enable in-VPC/air-gapped hosting so confidential files stay internal.

- OpenAI official documentation
- Anthropic official documentation
- Meta Llama official documentation
- Google Gemini / AI Studio official documentation
"""

def main(output_path: str = "task1_foundation_models_comparison.md") -> None:
    path = Path(output_path)
    path.write_text(SUBMISSION_MD.strip() + "\n", encoding="utf-8")
    print(f"Wrote {path.resolve()}")

if __name__ == "__main__":
    main()