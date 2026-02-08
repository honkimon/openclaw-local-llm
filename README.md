# Local LLM - OpenClaw Skill

**Query local LLM servers (LM Studio, Ollama, etc.) without burning paid API tokens.**

## What This Skill Does

Provides an OpenClaw skill that lets you use local LLMs for:
- Code generation and examples
- Documentation and explanations  
- Exploratory/draft work
- Simple scripts and utilities

**Cost:** $0 (runs on your hardware)

## Quick Start

### 1. Install the Skill

```bash
openclaw skills install local-llm.skill
```

### 2. Set Up Your Local LLM Server

**Option A: LM Studio (Easiest)**
1. Download [LM Studio](https://lmstudio.ai/)
2. Search and download a model (try "Qwen 2.5 Coder 14B")
3. Load the model
4. Enable the server (Server tab, default port 1234)

**Option B: Ollama**
1. Install [Ollama](https://ollama.ai/)
2. Pull a model: `ollama pull qwen2.5-coder:14b`
3. Server runs automatically on port 11434

### 3. Configure (Optional)

**Default:** Works out of the box with LM Studio on `localhost:1234`

**Custom endpoint:** Set environment variable or OpenClaw config:

```bash
export LM_STUDIO_URL="http://localhost:1234/v1/chat/completions"
```

Or in `~/.openclaw/openclaw.json`:
```json
{
  "skills": {
    "entries": {
      "local-llm": {
        "env": {
          "LM_STUDIO_URL": "http://192.168.1.100:1234/v1/chat/completions"
        }
      }
    }
  }
}
```

### 4. Use It

Ask OpenClaw to use the local model:

> "Use the local model to write a Python function for sorting"

Or call the script directly:

```bash
~/.openclaw/skills/local-llm/scripts/query_llm.py "Explain how decorators work in Python"
```

## Features

- ✅ Works with any OpenAI-compatible local server
- ✅ Auto-detects available models
- ✅ Configurable via env vars or OpenClaw config
- ✅ No API keys required
- ✅ Zero cost
- ✅ Privacy-preserving (everything stays local)

## Supported Servers

- **LM Studio** (recommended for beginners)
- **Ollama**
- **llama.cpp server**
- **vLLM**
- **LocalAI**
- Any OpenAI-compatible endpoint

## Environment Variables

- `LM_STUDIO_URL` - Server endpoint (default: `http://localhost:1234/v1/chat/completions`)
- `LM_STUDIO_MODEL` - Model ID (default: auto-detect)

## Command-Line Options

```bash
query_llm.py "your prompt" [options]

Options:
  --endpoint URL          Server endpoint
  --model ID              Model to use (auto-detects if omitted)
  --system PROMPT         System prompt
  --max-tokens N          Max response tokens (default: 2000)
  --temperature N         0.0-1.0, randomness (default: 0.7)
  --list-models           Show available models
```

## Examples

**Basic usage:**
```bash
query_llm.py "Write a function to reverse a string"
```

**With system prompt:**
```bash
query_llm.py "Explain recursion" \
  --system "You are a CS professor teaching beginners"
```

**Custom endpoint (remote server):**
```bash
query_llm.py "Generate a REST API example" \
  --endpoint "http://192.168.1.100:1234/v1/chat/completions"
```

**List models:**
```bash
query_llm.py --list-models
```

## Recommended Models

**For coding:**
- Qwen 2.5 Coder (7B/14B) - excellent code quality
- DeepSeek Coder (6B/33B) - strong reasoning
- CodeLlama (13B) - Meta's coding model

**For general use:**
- Llama 3.1 (8B) - good balance
- Mistral (7B) - fast and capable
- Phi-3 (3.8B) - surprisingly good for size

## When to Use

✅ **Use local LLM for:**
- Code examples and snippets
- Quick explanations
- Documentation generation
- Exploratory work
- Learning and experimentation

❌ **Use cloud LLM (GPT-4/Claude) for:**
- Production-critical code
- Complex multi-step reasoning
- Latest framework knowledge
- High-stakes decisions

## Troubleshooting

**"Connection Error"**
- Make sure LM Studio (or your server) is running
- Check the port (default: 1234 for LM Studio, 11434 for Ollama)
- Test: `curl http://localhost:1234/v1/models`

**"No models found"**
- Load a model in LM Studio
- For Ollama: `ollama list` to see downloaded models

**Slow responses**
- Normal for larger models on CPU
- Try a smaller model (7B-14B works well)
- Enable GPU acceleration if available

## Contributing

Found a bug or have a suggestion? This skill was created for the OpenClaw community.

Share improvements on:
- [OpenClaw Discord](https://discord.com/invite/clawd)
- [ClawHub](https://clawhub.com) (publish your fork!)

## License

MIT - use freely, commercially or personally.

## Credits

Created by: Clawberinbot & honkimon  
Built with: OpenClaw skill-creator  
Tested on: LM Studio with Qwen 2.5 Coder 14B
