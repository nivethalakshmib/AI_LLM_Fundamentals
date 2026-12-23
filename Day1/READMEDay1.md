# Week 4, Day 1: LLM Fundamentals

A practical learning repository covering **foundation models, tokenization, API cost estimation, large language model capabilities, and limitations**. The activities are organized into two halves and are based on the Week 4, Day 1 training briefs.

> **Repository status:** This README describes the lab requirements and the expected outputs. Experiment results, token counts, provider prices, ratings, and timings should be added from actual runs before claiming completion.

## Learning objectives

- Compare GPT (OpenAI), Claude (Anthropic), Llama (Meta), and Gemini (Google).
- Understand pre-training, foundation models, model weights, tokens, and context windows.
- Count tokens in different text formats and estimate usage costs.
- Evaluate five LLM capabilities using prompts, responses, and quality ratings.
- Test common LLM limitations and propose safeguards for business use.

## Part 1: Foundation Models and Token Cost

### Task 1: Foundation Models Comparison

Compare the four model families using the following fields:

| Model family | Owner | Open/closed weights | Context window | Strengths | Typical use |
| --- | --- | --- | --- | --- | --- |
| GPT | OpenAI | To research | Model/version dependent | To research | To research |
| Claude | Anthropic | To research | Model/version dependent | To research | To research |
| Llama | Meta | To research | Model/version dependent | To research | To research |
| Gemini | Google | To research | Model/version dependent | To research | To research |

Additional deliverables:
- Explain **“pre-trained on massive text”** and **“foundation model”** in five lines.
- List five tasks a foundation model can perform without retraining.
- Select and justify a model for a **customer-support bot**.
- Select and justify a model for a **private, on-premise document tool**.
- Provide a one-page comparison and links to the official sources used.

### Task 2: Tokens and Cost

Use `tiktoken` to analyze five inputs:
1. A sentence
2. A paragraph
3. A page of text
4. A JSON object
5. A Tamil or Hindi sentence

For each input, record the **word count, token count, and words per token**. Compare the results against the approximate guideline of **0.75 words per token** and check whether each input fits within **8k** and **128k** token context windows.

Implement a cost estimator with this interface:

`estimate_cost(input_tokens, output_tokens, price_in, price_out)`

Here, `price_in` and `price_out` are prices **per 1 million tokens**:

`cost = (input_tokens / 1_000_000 × price_in) + (output_tokens / 1_000_000 × price_out)`

Monthly scenario to evaluate:

| Parameter | Value |
| --- | ---: |
| Chats per day | 1,000 |
| Input tokens per chat | 1,500 |
| Output tokens per chat | 400 |
| Assumed days per month | 30 |
| Monthly input tokens | 45,000,000 |
| Monthly output tokens | 12,000,000 |

**Monthly estimated cost = `45 × price_in + 12 × price_out`** (in the provider's billing currency, under the 30-day assumption). Populate the price values from the selected provider's **current official pricing page** and record the model and date checked. Actual charges depend on the provider's billing terms and usage.

**Bonus:** Compare how the same sentence is tokenized by two different tokenizers.

## Part 2: LLM Capabilities and Limitations

### Task 1: Capabilities Lab

Run one prompt for each of the following tasks:

1. Summarization
2. Classification
3. Information extraction
4. Translation
5. Code generation

Record all runs in this format:

| Task | Prompt | Answer | Rating (1–5) | Tokens | Time |
| --- | --- | --- | --- | --- | --- |
| Summarization | Pending run | Pending run | Pending | Pending | Pending |
| Classification | Pending run | Pending run | Pending | Pending | Pending |
| Extraction | Pending run | Pending run | Pending | Pending | Pending |
| Translation | Pending run | Pending run | Pending | Pending | Pending |
| Code generation | Pending run | Pending run | Pending | Pending | Pending |

For every answer, explain what could be improved. Identify the **best** and **worst** performing tasks and explain the differences in four lines. Record elapsed time and token usage for each call; if a chat tool does not report token usage, label it as an estimate rather than an exact count.

### Task 2: Limitations Lab

Perform and document these experiments:

| Limitation | Experiment | What to record |
| --- | --- | --- |
| Knowledge cutoff | Ask about a very recent event | Answer and whether it is current |
| Hallucination | Ask for a nonexistent reference; repeat with “say I don't know if unsure” | Both responses and verification |
| Context length | Place a fact in the middle of a long passage and ask for it | Whether the model retrieves the fact |
| Reasoning errors | Test multi-step arithmetic and a logic puzzle | Model answers versus manually checked answers |

**Five suggested safeguards for a business application:**

1. Ground factual answers in verified business documents and cite sources.
2. Validate outputs, calculations, and structured data before use.
3. Require human review for high-impact decisions.
4. Limit input size and test retrieval across long contexts.
5. Log failures, monitor quality, and allow the application to say it does not know.

These safeguards are recommendations; they are **not experiment findings**.

**Bonus:** Repeat the hallucination prompt at **temperature 0** and **temperature 1.0**, if the model/API exposes that parameter, then compare the answers.

## Suggested repository structure

Organize completed submissions like this (not all files are included here):

- `README.md` — project overview and lab guide
- `foundation_models_comparison.md` — comparison, recommendations, and sources
- `token_analysis.csv` — token counts and context-window checks
- `token_cost.py` — cost estimation implementation
- `capabilities_results.csv` — prompts, responses, ratings, token usage, and timing
- `limitations_results.md` — experiments, verification, and safeguards

## Setup and usage

1. Install Python 3 and create a virtual environment (recommended).
2. Install the tokenizer dependency with `pip install tiktoken`.
3. Run the token analysis and cost calculation scripts **once they have been added to the repository**.
4. Run the experiments through a supported LLM API or chat interface.
5. Save the resulting evidence in the relevant CSV/Markdown files and update the README with real takeaways.
6. Do not commit API keys or sensitive input text. Use environment variables for credentials.

## References

Model documentation and pricing (verify individual model versions and latest prices):
- [OpenAI](https://platform.openai.com/docs/overview) · [Pricing](https://openai.com/api/pricing/)
- [Anthropic](https://docs.anthropic.com/)  
- [Meta Llama](https://www.llama.com/)  
- [Google Gemini](https://ai.google.dev/)
- [tiktoken package](https://pypi.org/project/tiktoken/)

## Completion checklist

- [ ] Model comparison, explanations, use cases, and sources
- [ ] Five tokenization samples with counts and context checks
- [ ] Cost estimation function and priced monthly scenario
- [ ] Five capability runs, ratings, improvement notes, timing, and tokens
- [ ] Four limitations experiments and five safeguards
- [ ] Optional tokenizer and temperature comparisons

---