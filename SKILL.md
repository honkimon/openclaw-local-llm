---
name: local-llm
description: Query local LM Studio or any OpenAI-compatible LLM server (like Ollama, llama.cpp, vLLM) for coding tasks, explanations, or text generation without using paid API tokens. Use when the user explicitly asks to use a local model, or for low-stakes tasks like code examples, documentation, simple scripts, or exploratory work where perfect accuracy isn't critical.
---

# Local LLM (LM Studio / OpenAI-compatible)

Query any local LLM server for **free, token-less inference**.

Works with:
- **LM Studio** (most common)
- **Ollama**
- **llama.cpp server**
- **vLLM**
- **LocalAI**
- Any OpenAI-compatible endpoint

## Configuration

Set via environment variables or OpenClaw skill config:

**Option 1: Environment variables**
```bash
export LM_STUDIO_URL="http://localhost:1234/v1/chat/completions"
export LM_STUDIO_MODEL="qwen/qwen2.5-coder-14b"  # Optional, auto-detects if omitted
```

**Option 2: OpenClaw config** (`~/.openclaw/openclaw.json`)
```json
{
  "skills": {
    "entries": {
      "local-llm": {
        "env": {
          "LM_STUDIO_URL": "http://192.168.1.100:1234/v1/chat/completions",
          "LM_STUDIO_MODEL": "qwen/qwen2.5-coder-14b"
        }
      }
    }
  }
}
```

**Default:** `http://localhost:1234/v1/chat/completions` (LM Studio default)

## When to Use

✅ **Good for:**
- Code generation and examples
- Documentation/comments
- Explanations of concepts
- Simple scripts or utilities
- Exploratory/draft work
- Tasks where GPT-4/Claude might be overkill

❌ **Not good for:**
- Critical production code
- Complex multi-step reasoning
- Tasks requiring latest knowledge (model-dependent)
- High-stakes decisions
- Anything requiring guaranteed accuracy

## Usage

Basic query:

```bash
{baseDir}/scripts/query_llm.py "Your prompt here"
```

With system prompt:

```bash
{baseDir}/scripts/query_llm.py "Write a function to parse JSON" \
  --system "You are a Python expert focused on clean, readable code"
```

Custom endpoint and model:

```bash
{baseDir}/scripts/query_llm.py "Explain asyncio" \
  --endpoint "http://192.168.1.100:1234/v1/chat/completions" \
  --model "qwen/qwen2.5-coder-14b"
```

List available models:

```bash
{baseDir}/scripts/query_llm.py --list-models
```

With custom parameters:

```bash
{baseDir}/scripts/query_llm.py "Explain recursion" \
  --max-tokens 1000 \
  --temperature 0.3
```

## Parameters

- `prompt` (required): The question or task
- `--endpoint`: Server URL (default: $LM_STUDIO_URL or http://localhost:1234/v1/chat/completions)
- `--model`: Model ID (default: auto-detect from /models endpoint)
- `--system`: System prompt to set context/role
- `--max-tokens`: Max response length (default: 2000)
- `--temperature`: Randomness 0.0-1.0 (default: 0.7, lower = more deterministic)
- `--list-models`: Show available models

## Common Endpoints

**LM Studio:**
```
http://localhost:1234/v1/chat/completions
```

**Ollama:**
```
http://localhost:11434/v1/chat/completions
```

**llama.cpp server:**
```
http://localhost:8080/v1/chat/completions
```

**Over network (replace with your server IP):**
```
http://192.168.1.100:1234/v1/chat/completions
```

## Best Practices

**Do:**
- Use for code snippets and examples
- Use for "how do I...?" questions
- Try local first for simple tasks
- Check output for accuracy (models vary in quality)

**Don't:**
- Use for anything that could break production systems
- Trust it blindly (always review output)
- Use for tasks requiring GPT-4/Claude-level reasoning
- Expect it to know about very recent frameworks/APIs

## Troubleshooting

**"Connection Error: Is LM Studio running?"**
- Start LM Studio and load a model
- Verify the server is enabled (Server tab in LM Studio)
- Check the correct port (default: 1234)
- Test endpoint: `curl http://localhost:1234/v1/models`

**"No models found"**
- Load a model in LM Studio (Models tab)
- Verify the model is actually loaded (should show in Server tab)
- Try `--list-models` to debug

**Slow responses:**
- Normal for larger models or CPU-only inference
- Consider smaller models (7B-14B params work well)
- Reduce `--max-tokens` for faster responses
- Check if GPU acceleration is enabled

**Poor output quality:**
- Try different models (coding-specific models work best for code)
- Adjust temperature (0.3-0.5 for code, 0.7-0.9 for creative)
- Add a system prompt to guide the model
- Be more specific in your prompt
- Consider using Claude/GPT-4 for complex tasks instead

## Recommended Models

**For coding:**
- Qwen 2.5 Coder (7B/14B/32B)
- DeepSeek Coder (6B/33B)
- CodeLlama (7B/13B/34B)

**For general use:**
- Llama 3.1 (8B/70B)
- Mistral (7B)
- Phi-3 (mini/small/medium)

Install models via LM Studio's search/download feature.

## Examples

**Code generation:**
```bash
{baseDir}/scripts/query_llm.py "Write a Python function to validate email addresses" \
  --system "You are an expert Python developer"
```

**Explain a concept:**
```bash
{baseDir}/scripts/query_llm.py "Explain how async/await works in Python" \
  --temperature 0.8
```

**Generate tests:**
```bash
{baseDir}/scripts/query_llm.py "Write pytest tests for this function: [paste code]" \
  --max-tokens 1500
```

**Document code:**
```bash
{baseDir}/scripts/query_llm.py "Add docstrings to this Python class: [paste code]" \
  --temperature 0.3
```
