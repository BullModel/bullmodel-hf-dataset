---
license: mit
task_categories:
  - text-generation
tags:
  - llm
  - pricing
  - benchmarks
  - throughput
  - openai-compatible
pretty_name: BullModel Live LLM Pricing & Throughput Benchmarks
size_categories:
  - n<1K
configs:
  - config_name: default
    data_files:
      - split: train
        path: data/models.jsonl
---

# BullModel Live LLM Pricing & Speed Benchmarks Dataset

Tabular benchmark and wholesale pricing snapshot covering **220+ frontier and open-weight AI models** (`Anthropic Claude`, `OpenAI GPT`, `Google Gemini`, `DeepSeek`, `Qwen`, `Grok`, `GLM`, `Kimi`), updated from BullModel's public comparison feed.

- **Interactive Live Dashboard (HF Space)**: https://huggingface.co/spaces/bullmodel/ai-model-pricing
- **Direct Live Web App**: https://bullmodel-ai-model-pricing.static.hf.space/
- **Full Matrix & API Console**: https://www.bullmodel.com/compare/ · https://www.bullmodel.com/console/sign-in
- **MCP Server**: `npx -y bullmodel-mcp` / `uvx bullmodel-mcp`

## Schema (`data/models.jsonl` & `data/models.csv`)

| Column | Type | Description |
| --- | --- | --- |
| `model_id` | string | Unified OpenAI/Anthropic-compatible model identifier |
| `provider` | string | Upstream model family (`anthropic`, `openai`, `google`, `deepseek`, `alibaba`, etc.) |
| `input_per_1m_usd` | float | Input price per 1,000,000 tokens (USD) |
| `output_per_1m_usd` | float | Output price per 1,000,000 tokens (USD) |
| `cache_in_per_1m_usd` | float / null | Prompt-cache read price per 1,000,000 tokens (USD) |
| `discount_pct` | float | Percentage savings compared to official retail pricing |
| `speed_tok_s` | float / null | Measured output throughput in tokens/sec |
| `ttft_s` | float / null | Measured time to first token in seconds |
| `updated_at` | string | Snapshot ISO-8601 timestamp |

## Usage

```python
import pandas as pd

df = pd.read_json("hf://datasets/bullmodel/llm-pricing-and-speed/data/models.jsonl", lines=True)
print(df.sort_values("discount_pct", ascending=False).head(10))
```
