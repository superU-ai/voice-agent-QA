"""
AssemblyAI Plugin
https://assemblyai.com
AI speech-to-text with real-time transcription and audio intelligence.
"""


class AssemblyAIPlugin:
    name = "assemblyai"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    def connect(self):
        raise NotImplementedError

    def run_qa(self, test_case: dict) -> dict:
        raise NotImplementedError
