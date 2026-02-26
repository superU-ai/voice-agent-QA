"""
Bland AI Plugin
https://bland.ai
AI phone calling platform for enterprise voice agents.
"""


class BlandPlugin:
    name = "bland"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    def connect(self):
        raise NotImplementedError

    def run_qa(self, test_case: dict) -> dict:
        raise NotImplementedError
