"""
Vapi Plugin
https://vapi.ai
Voice AI platform for building, testing, and deploying voice agents.
"""


class VapiPlugin:
    name = "vapi"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    def connect(self):
        raise NotImplementedError

    def run_qa(self, test_case: dict) -> dict:
        raise NotImplementedError
