class VoiceAgent:
    """
    A class representing a Voice AI Agent for testing and benchmarking.
    """

    def __init__(self, name: str, description: str, config: dict | None = None):
        self.name = name
        self.agent_description = description
        self.config = config or {}
        self.is_connected = False

    async def connect(self):
        """
        Establishes a connection to the Voice AI platform.
        """
        print(f"Connecting to Voice Agent: {self.name}...")
        # Connection logic (e.g., API handshake, WebSocket initialization) would go here
        self.is_connected = True
        print(f"Success: Connected to {self.name} ({self.agent_description})")

    async def send_data(self, data):
        """
        Sends data to the Voice AI platform.
        """
        print(f"Sending data to Voice Agent: {self.name}...")
        # Data sending logic would go here
        print(f"Success: Data sent to {self.name}")

    async def run_tests(self, **kwargs):
        """
        Executes the benchmark test suite via the VoiceQA system.
        """
        from VOICE_QA import VoiceQA
        qa_system = VoiceQA(self)
        await qa_system.test(**kwargs)

if __name__ == "__main__":
    import asyncio
    # Example Usage:
    my_agent = VoiceAgent(
        name="SupportBot_v3",
        description="Restructured class-based agent for advanced QA."
    )
    
    # We can run tests directly - it will auto-connect via VoiceQA
    asyncio.run(my_agent.run_tests(
        barge_in=True,
        info_accuracy=True,
        jailbreak_robustness=True,
        concurrency=10
    ))
