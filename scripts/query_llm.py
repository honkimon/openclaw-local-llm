#!/usr/bin/env python3
"""
Query local LM Studio instance without hitting paid APIs.
Supports any OpenAI-compatible local LLM server.
"""

import sys
import os
import json
import argparse
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

# Default to localhost, but can be overridden via env var or args
DEFAULT_URL = os.getenv("LM_STUDIO_URL", "http://localhost:1234/v1/chat/completions")
DEFAULT_MODEL = os.getenv("LM_STUDIO_MODEL", None)  # Auto-detect if not specified

def get_available_models(base_url):
    """Query the /models endpoint to get available models."""
    models_url = base_url.replace('/chat/completions', '/models')
    
    try:
        req = Request(models_url)
        with urlopen(req, timeout=5) as response:
            result = json.loads(response.read().decode('utf-8'))
            if 'data' in result and len(result['data']) > 0:
                return [model['id'] for model in result['data']]
    except Exception:
        pass
    
    return []

def query_local_llm(prompt, endpoint=None, model=None, system_prompt=None, max_tokens=2000, temperature=0.7):
    """Send a query to the local LM Studio instance."""
    
    endpoint = endpoint or DEFAULT_URL
    
    # Auto-detect model if not specified
    if not model:
        models = get_available_models(endpoint)
        if models:
            model = models[0]  # Use first available model
            print(f"Using model: {model}", file=sys.stderr)
        else:
            model = "auto"  # Fallback
    
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})
    
    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "stream": False
    }
    
    try:
        req = Request(
            endpoint,
            data=json.dumps(payload).encode('utf-8'),
            headers={'Content-Type': 'application/json'}
        )
        
        with urlopen(req, timeout=120) as response:
            result = json.loads(response.read().decode('utf-8'))
            return result['choices'][0]['message']['content']
    
    except HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.reason}", file=sys.stderr)
        print(f"Check that LM Studio is running at: {endpoint}", file=sys.stderr)
        sys.exit(1)
    except URLError as e:
        print(f"Connection Error: {e.reason}", file=sys.stderr)
        print(f"Is LM Studio running? Tried: {endpoint}", file=sys.stderr)
        sys.exit(1)
    except KeyError as e:
        print(f"Unexpected response format: missing {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Query local LM Studio or any OpenAI-compatible LLM server",
        epilog="Environment variables: LM_STUDIO_URL, LM_STUDIO_MODEL"
    )
    parser.add_argument(
        "prompt",
        nargs='?',  # Make prompt optional when --list-models is used
        help="The prompt/question to send to the local LLM"
    )
    parser.add_argument(
        "--endpoint",
        help="LM Studio endpoint URL (default: $LM_STUDIO_URL or http://localhost:1234/v1/chat/completions)",
        default=None
    )
    parser.add_argument(
        "--model",
        help="Model ID to use (default: auto-detect from /models endpoint)",
        default=DEFAULT_MODEL
    )
    parser.add_argument(
        "--system",
        help="System prompt to set context",
        default=None
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=2000,
        help="Maximum tokens in response (default: 2000)"
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.7,
        help="Temperature for response randomness (default: 0.7)"
    )
    parser.add_argument(
        "--list-models",
        action="store_true",
        help="List available models and exit"
    )
    
    args = parser.parse_args()
    
    endpoint = args.endpoint or DEFAULT_URL
    
    # List models if requested
    if args.list_models:
        models = get_available_models(endpoint)
        if models:
            print("Available models:")
            for model in models:
                print(f"  - {model}")
        else:
            print(f"No models found at {endpoint}")
        sys.exit(0)
    
    # Require prompt if not listing models
    if not args.prompt:
        parser.error("prompt is required (unless using --list-models)")
    
    response = query_local_llm(
        args.prompt,
        endpoint=endpoint,
        model=args.model,
        system_prompt=args.system,
        max_tokens=args.max_tokens,
        temperature=args.temperature
    )
    
    print(response)

if __name__ == "__main__":
    main()
