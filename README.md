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

The framework is built on an **asynchronous** architecture. Use the `VoiceAgent` class or its specialized subclasses (like `LiveKitAgent`) to run your benchmarks.

### Basic Usage

```python
import asyncio
from Voice_Agent import VoiceAgent

async def run_qa():
    agent = VoiceAgent(
        name="MyBot",
        description="Standard support agent"
    )

    # Run tests directly on the agent
    await agent.run_tests(
        barge_in=True,
        info_accuracy=True,
        concurrency=5
    )

asyncio.run(run_qa())
```

### LiveKit Integration

Connect to a real-time room using the `LiveKitAgent`.

```python
import asyncio
from plugins.livekit import LiveKitAgent

async def test_livekit():
    agent = LiveKitAgent(config={
        "url": "wss://your-project.livekit.cloud",
        "token": "your-access-token"
    })

    # The agent will auto-connect using your credentials
    await agent.run_tests(ttft=True, responsiveness=True)

asyncio.run(test_livekit())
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
