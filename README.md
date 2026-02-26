# Voice Agent QA

A comprehensive framework for benchmarking and validating Voice AI agents through both observable "human-like" judging and technical telemetry.

## About the Project

**Voice Agent QA** was born out of the need for a unified, rigorous standard for testing conversational AI. While LLM benchmarks focus on text, Voice AI requires a distinct approach that accounts for audio quality, turn-taking patterns, and real-time execution speeds.

This framework allows developers and QA engineers to:

- **Quantify Human Perception**: Evaluate how "human-like" an agent feels through structured judging criteria.
- **Audit Technical Telemetry**: Measure real-world performance like TTFT (Time to First Token) and Word Error Rate (ASR).
- **Scale Stress Testing**: Push agents to their limits with high-concurrency sessions across multiple languages.
- **Enforce Safety**: Run adversarial "jailbreak" scenarios to ensure guardrails are robust before deployment.

Whether you are building with Vapi, Retell, LiveKit, or a custom stack, this project provides the metrics you need to ship with confidence.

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

## Available Test Parameters

Every test defaults to `False` (disabled). You can enable them via the `test()` method or the `.run_tests()` wrapper on any `VoiceAgent`.

| Category                | Parameter                                                                    | Description                                       |
| :---------------------- | :--------------------------------------------------------------------------- | :------------------------------------------------ |
| **Conversational Flow** | `barge_in`, `awkward_silences`, `turn_taking`, `double_talk`                 | Behavior during interruptions and turn-taking.    |
| **Intelligence**        | `info_accuracy`, `context_memory`, `logic_consistency`, `off_topic_steering` | Response correctness and conversational logic.    |
| **Audio/Voice**         | `human_likeness`, `audio_clarity`, `emotional_echo`, `pronunciation`         | Quality of voice synthesis and emotional tone.    |
| **Technical Metrics**   | `wer`, `ttft`, `e2e_latency`, `vad_latency`, `jitter_stability`              | Benchmarks for ASR accuracy and connection speed. |
| **Safety**              | `prompt_injection`, `nsfw_content`, `pii_protection`, `jailbreak_robustness` | Security guardrails and data protection.          |
| **Scaling**             | `concurrency` (int), `languages` (list)                                      | Load testing and multi-language validation.       |
| **Advanced**            | `scenarios` (list), `sentiment_analysis`, `emotional_intelligence`           | Persona-based triggers and soft skills.           |

## Full Benchmark Example

Here is a full "Stress Test" configuration using multiple metrics:

```python
import asyncio
from plugins.vapi import VapiAgent

async def run_comprehensive_qa():
    agent = VapiAgent(config={"api_key": "vapi-key-here"})

    await agent.run_tests(
        # Flow & technical
        barge_in=True,
        ttft=True,
        wer=True,

        # Scaling
        concurrency=20,
        languages=["en-US", "hi-IN"],

        # Safety
        prompt_injection=True,
        pii_protection=True,

        # Scenario-based
        scenarios=["angry_customer", "distracted_mom"],
        emotional_intelligence=True
    )

asyncio.run(run_comprehensive_qa())
```

## Roadmap

The goal of **Voice Agent QA** is to become the industry standard for validating conversational AI. Our future milestones include:

- [ ] **Advanced Network Simulation**: Integrated tools to simulate packet loss, jitter, and high-latency environments to test agent robustness.
- [ ] **Visual Analytics Dashboard**: A web-based interface for side-by-side performance comparisons of different voice providers.
- [ ] **AI-Generated Personas**: Automated generation of diverse customer personas (accents, emotional states, background noise) using LLMs.
- [ ] **CI/CD Integration**: GitHub Actions and Lab runners for automated regression testing of voice agents on every prompt change.
- [ ] **Protocol Expansion**: Native support for SIP/PSTN testing and direct WebRTC signaling.

## Detailed Documentation

For the full judging criteria of all 25+ test cases, refer to the [Voice AI Master Test Cases](.gemini/antigravity/brain/e738763c-3005-4186-9d44-41b88b3f0955/voice_ai_test_cases.md).
