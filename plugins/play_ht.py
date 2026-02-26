"""
PlayHT Plugin
https://play.ht
AI text-to-speech and voice cloning platform.
"""


class PlayHTPlugin:
    name = "play_ht"

    def __init__(self, config: dict | None = None):
        self.config = config or {}

    def connect(self):
        raise NotImplementedError

    def run_qa(self, test_case: dict) -> dict:
        raise NotImplementedError
