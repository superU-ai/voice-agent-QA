"""
Cartesia Plugin
https://cartesia.ai
Real-time, low-latency text-to-speech voice AI.
"""


class CartesiaPlugin:
    name = "cartesia"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    def connect(self):
        raise NotImplementedError

    def run_qa(self, test_case: dict) -> dict:
        raise NotImplementedError
