import os
import litellm
from dotenv import load_dotenv

# Load environment variables for various providers
load_dotenv()

# Suppress LiteLLM logging/helpful links
litellm.set_verbose = False
litellm.suppress_debug_info = True

class LLMClient:
    """
    A unified client for interacting with multiple LLM providers via LiteLLM.
    Supports OpenAI, Azure, Gemini, Anthropic (Claude), Groq, Moonshot, and more.
    """

    def __init__(self, model: str = "gpt-4o", temperature: float = 1.0, max_tokens: int = 1000):
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens

    async def chat(self, messages: list, **kwargs) -> str:
        """
        Sends a chat completion request to the configured model.
        """
        try:
            response = await litellm.acompletion(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                **kwargs
            )
            content = response.choices[0].message.content or ""
            if not content:
                print(f"[LLM] Warning: Received empty content from {self.model}")
            return content
        except Exception as e:
            print(f"Error calling LLM ({self.model}): {e}")
            return f"Error: {str(e)}"

# Example usage and quick test
if __name__ == "__main__":
    import asyncio

    async def test_llm():
        # Example 1: Default OpenAI
        client = LLMClient(model="gpt-4o")
        print("\n--- Testing OpenAI ---")
        # print(await client.chat([{"role": "user", "content": "Say hello!"}]))

        # Example 2: Groq (requires GROQ_API_KEY in .env)
        # groq_client = LLMClient(model="groq/llama3-8b-8192")
        # print("\n--- Testing Groq ---")

        # Example 3: Azure (requires AZURE_API_KEY, AZURE_API_BASE, etc.)
        # azure_client = LLMClient(model="azure/<your-deployment-name>")

        # Example 4: Gemini (requires GEMINI_API_KEY)
        # gemini_client = LLMClient(model="gemini/gemini-1.5-pro")
        
        print("LiteLLM is configured. Add your API keys to .env to test real models.")

    asyncio.run(test_llm())
