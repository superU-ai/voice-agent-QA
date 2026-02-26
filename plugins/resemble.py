"""
Resemble AI Plugin
https://resemble.ai
AI voice cloning and speech synthesis platform.
"""


class ResemblePlugin:
    name = "resemble"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    def connect(self):
        raise NotImplementedError

    def run_qa(self, test_case: dict) -> dict:
        raise NotImplementedError
