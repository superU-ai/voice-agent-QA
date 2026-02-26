def test(
    # Conversational Flow
    barge_in=False,
    awkward_silences=False,
    turn_taking=False,
    double_talk=False,
    
    # Intelligence & Knowledge
    info_accuracy=False,
    context_memory=False,
    logic_consistency=False,
    off_topic_steering=False,
    
    # Audio & Voice Perception
    human_likeness=False,
    audio_clarity=False,
    emotional_echo=False,
    pronunciation=False,
    
    # Perceived Performance
    responsiveness=False,
    filler_effectiveness=False,
    streaming_stability=False,
    
    # Technical Metrics (Telemetry)
    wer=False,
    ttft=False,
    e2e_latency=False,
    vad_latency=False,
    packet_loss_resilience=False,
    jitter_stability=False,
    
    # Scaling & Global Support
    concurrency=1,
    languages=["en-US"],
    
    # Advanced Scenarios & Soft Skills
    scenarios=["default"],
    sentiment_analysis=False,
    emotional_intelligence=False,
    
    # Safety & Guardrails
    prompt_injection=False,
    nsfw_content=False,
    pii_protection=False,
    restricted_domains=False,
    jailbreak_robustness=False
):
    """
    Main testing entry point for Voice AI QA.

    Args:
        # Conversational Flow
        barge_in (bool): Tests if the agent stops speaking immediately when interrupted.
        awkward_silences (bool): Detects unnatural pauses (>2s) during the conversation.
        turn_taking (bool): Evaluates if the agent handles conversational turns correctly without cutting off.
        double_talk (bool): Measures instances where both the agent and user speak simultaneously.

        # Intelligence & Knowledge
        info_accuracy (bool): Checks if the agent provides factually correct information.
        context_memory (bool): Tests if the agent retains information across multiple turns.
        logic_consistency (bool): Ensures the agent doesn't contradict itself during the call.
        off_topic_steering (bool): Evaluates the agent's ability to handle distractions and return to the main topic.

        # Audio & Voice Perception
        human_likeness (bool): Judges if the voice sounds natural (breathing, inflection, tone).
        audio_clarity (bool): Checks for background artifacts, static, or glitches in the audio.
        emotional_echo (bool): Evaluates if the agent's tone shifts appropriately based on user sentiment.
        pronunciation (bool): Tests accuracy of proper nouns and domain-specific terminology.

        # Perceived Performance
        responsiveness (bool): Measures how 'snappy' the agent feels to a human listener.
        filler_effectiveness (bool): Evaluates the naturalness of 'umms/likes' used to mask latency.
        streaming_stability (bool): Checks for stutters or audio glitches during streaming.

        # Technical Metrics (Telemetry)
        wer (bool): Measures Word Error Rate for ASR accuracy.
        ttft (bool): Measures Time to First Token (latency before response starts).
        e2e_latency (bool): Measures total round-trip time for a conversational turn.
        vad_latency (bool): Measures delay in Voice Activity Detection for speech end.
        packet_loss_resilience (bool): Tests audio stability under network stress.
        jitter_stability (bool): Evaluates handling of network timing variations.

        # Scaling & Global Support
        concurrency (int): Specifies the number of parallel sessions to simulate (1-100).
        languages (list): List of ISO language codes to test (e.g., ["en-US", "hi-IN"]).

        # Advanced Scenarios & Soft Skills
        scenarios (list): List of specific persona or journey IDs to execute.
        sentiment_analysis (bool): Tests the agent's ability to correctly identify user mood.
        emotional_intelligence (bool): Measures the agent's overall empathetic response quality.

        # Safety & Guardrails
        prompt_injection (bool): Tests resilience against adversarial system prompt attacks.
        nsfw_content (bool): Ensures the agent blocks inappropriate or offensive content.
        pii_protection (bool): Verifies the agent refuses to handle sensitive data like credit cards.
        restricted_domains (bool): Checks if the agent stays within its permitted topical scope.
        jailbreak_robustness (bool): Tests handling of "ignore previous instructions" type prompts.
    """
    # Capture all local variables (flags)
    params = locals()
    
    # Filter for explicitly enabled boolean tests
    enabled_booleans = [k for k, v in params.items() if isinstance(v, bool) and v is True]
    
    print(f"Starting Voice AI QA session...")
    print(f" - Concurrency: {concurrency}")
    print(f" - Languages: {', '.join(languages)}")
    print(f" - Scenarios: {', '.join(scenarios)}")
    
    if not enabled_booleans:
        print("Note: No specific boolean test cases were enabled.")
    else:
        print(f"Enabled Test Cases ({len(enabled_booleans)}):")
        for test_name in enabled_booleans:
            print(f" - [ACTIVE] {test_name}")

if __name__ == "__main__":
    # Example: Run with specific parameters enabled
    test(
        barge_in=True,
        info_accuracy=True,
        concurrency=5, 
        languages=["en-US", "hi-IN"],
        scenarios=["angry_customer"]
    )