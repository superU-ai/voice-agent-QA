"""
Retell AI Plugin
https://retellai.com
Conversational voice AI platform for building voice agents.
"""


class RetellPlugin:
    name = "retell"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    def connect(self):
        raise NotImplementedError

    def run_qa(self, test_case: dict) -> dict:
        raise NotImplementedError
