import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs, AsyncElevenLabs

load_dotenv()


class TTSClient:
    """
    ElevenLabs Text-to-Speech client for Voice Agent QA.

    Converts customer-only scripts (with <break> SSML pauses) into audio files.
    Uses the ElevenLabs Flash v2.5 model by default for low-latency synthesis.
    """

    DEFAULT_MODEL = "eleven_flash_v2_5"
    DEFAULT_VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"  # "George" — swap for any voice ID
    DEFAULT_OUTPUT_FORMAT = "mp3_44100_128"

    def __init__(
        self,
        api_key: str | None = None,
        voice_id: str | None = None,
        model_id: str | None = None,
        output_format: str | None = None,
    ):
        self.api_key = api_key or os.getenv("ELEVENLABS_API_KEY")
        if not self.api_key:
            raise ValueError(
                "ELEVENLABS_API_KEY not found. Set it in .env or pass api_key=."
            )

        self.voice_id = voice_id or os.getenv("ELEVENLABS_VOICE_ID", self.DEFAULT_VOICE_ID)
        self.model_id = model_id or os.getenv("ELEVENLABS_MODEL_ID", self.DEFAULT_MODEL)
        self.output_format = output_format or self.DEFAULT_OUTPUT_FORMAT

        # Sync client
        self._client = ElevenLabs(api_key=self.api_key)
        # Async client
        self._async_client = AsyncElevenLabs(api_key=self.api_key)

    def generate(self, text: str, output_path: str = "output.mp3") -> str:
        """
        Synchronously converts text to speech and saves to a file.

        Args:
            text: The script text (customer lines + <break> pauses).
            output_path: Where to save the audio file.

        Returns:
            The absolute path to the saved audio file.
        """
        print(f"[TTS] Generating audio with model={self.model_id}, voice={self.voice_id}...")

        audio = self._client.text_to_speech.convert(
            text=text,
            voice_id=self.voice_id,
            model_id=self.model_id,
            output_format=self.output_format,
        )

        # audio is a generator of bytes — write all chunks to file
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "wb") as f:
            for chunk in audio:
                if isinstance(chunk, bytes):
                    f.write(chunk)

        print(f"[TTS] Audio saved to: {path.resolve()}")
        return str(path.resolve())

    async def agenerate(self, text: str, output_path: str = "output.mp3") -> str:
        """
        Asynchronously converts text to speech and saves to a file.

        Args:
            text: The script text (customer lines + <break> pauses).
            output_path: Where to save the audio file.

        Returns:
            The absolute path to the saved audio file.
        """
        print(f"[TTS] Generating audio with model={self.model_id}, voice={self.voice_id}...")

        audio = await self._async_client.text_to_speech.convert(
            text=text,
            voice_id=self.voice_id,
            model_id=self.model_id,
            output_format=self.output_format,
        )

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "wb") as f:
            if hasattr(audio, "__aiter__"):
                async for chunk in audio:
                    if isinstance(chunk, bytes):
                        f.write(chunk)
            else:
                # Some SDK versions return bytes directly
                for chunk in audio:
                    if isinstance(chunk, bytes):
                        f.write(chunk)

        print(f"[TTS] Audio saved to: {path.resolve()}")
        return str(path.resolve())


# ── Quick test ──────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Example: a customer-only script with pauses
    sample_script = (
        'I am busy, I\'ll call later.\n'
        '<break time="2.0s" />\n'
        'No, can\'t talk right now.\n'
        '<break time="3.0s" />\n'
        'Fine, I\'ll call back tomorrow then.\n'
    )

    tts = TTSClient()
    saved = tts.generate(sample_script, output_path="output/test_call.mp3")
    print(f"Done → {saved}")
