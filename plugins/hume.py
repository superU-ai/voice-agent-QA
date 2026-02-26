"""
Hume AI Plugin
https://hume.ai
Empathic voice AI with emotion understanding.
"""


class HumePlugin:
    name = "hume"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    def connect(self):
        raise NotImplementedError

    def run_qa(self, test_case: dict) -> dict:
        raise NotImplementedError
