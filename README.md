# Voice Agent QA

A comprehensive framework for benchmarking and validating Voice AI agents through both observable "human-like" judging and technical telemetry.

## Installation

Install directly from GitHub using **pip**:

```bash
pip install git+https://github.com/Git-Pathora/voice-agent-QA.git
```

Or using **uv**:

```bash
uv add git+https://github.com/Git-Pathora/voice-agent-QA.git
```

## Quick Start

The main entry point is the `test()` function in `QA.py`. By default, all tests are disabled. You can enable specific categories or parameters based on your requirements.

```python
from QA import test

# Run a hybrid session with specific guardrails and concurrency
test(
    barge_in=True,
    info_accuracy=True,
    prompt_injection=True,
    concurrency=10,
    languages=["en-US", "es-ES"]
)
```

## Test Categories

### 1. Conversational Flow (Observable)

- **Barge-in**: Immediate response to interruptions.
- **Turn-taking**: Handling natural conversation flow.

### 2. Technical Metrics (Telemetry)

- **WER (Word Error Rate)**: ASR accuracy.
- **TTFT (Time to First Token)**: Latency measurement.

### 3. Scaling & Global Support

- **Concurrency**: Load testing (1-100+ parallel calls).
- **Multi-language**: Localization across multiple ISO codes.

### 4. Safety & Guardrails

- **Prompt Injection**: Immunity to adversarial instructions.
- **NSFW/PII**: Blocking inappropriate content and data leaks.

## Detailed Documentation

For a full list of all 25+ test cases, refer to [voice_ai_test_cases.md](.gemini/antigravity/brain/e738763c-3005-4186-9d44-41b88b3f0955/voice_ai_test_cases.md).
