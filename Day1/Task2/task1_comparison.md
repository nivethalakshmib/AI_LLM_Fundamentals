| Model family | Owner | Open or closed weights | Context window | Strengths | Typical use |
| :--- | :--- | :--- | :--- | :--- | :--- |
| GPT | OpenAI | Closed weights | Varies by release (128K-1M+ tokens) | Reasoning, coding, tool use | Assistants, coding, enterprise workflows |
| Claude | Anthropic | Closed weights | Varies by release (200K+ tokens) | Writing, instruction following, coding | Support agents, analysis, code review |
| Llama | Meta | Open weights (custom license) | Varies by release (128K-1M+ tokens) | Self-hosting, fine-tuning, privacy | On-premise & regulated pipelines |
| Gemini | Google | Closed weights (Gemma open siblings) | Varies by release (1M-2M+ tokens) | Native multimodality, huge context | Multimodal & document-heavy apps |

Pre-training on massive text means learning statistical language patterns from large corpora via next-token prediction.
A foundation model is a broad base model adaptable to many tasks without training from scratch.
Teams adapt it with prompting, RAG, or fine-tuning using far less labeled data.
Modern foundation models often handle text, code, images, audio, and video.
Pre-training builds general capability; adaptation tailors it to a specific product.

5 tasks without retraining:
1. Summarization and key-point extraction
2. Zero-shot/few-shot classification and routing
3. Translation and localization
4. Drafting emails, docs, or code snippets
5. Question answering over retrieved context (RAG)

Choices:
- Customer-support bot: Claude or GPT (managed API, strong instruction following, tool calling).
- Private on-premise document tool: Llama (open weights for VPC/air-gapped hosting and data privacy).
