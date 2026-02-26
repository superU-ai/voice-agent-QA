import asyncio
import os
import json
from plugins.livekit import LiveKitAgent
from livekit import api as livekit_api
import uuid

# --- Configuration & Credentials ---
LIVEKIT_URL = os.getenv("LIVEKIT_URL")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
LIVEKIT_AGENT_NAME = os.getenv("LIVEKIT_AGENT_NAME")

def generate_token_for_participant(call_uuid: str, identity: str, name: str, agent_metadata: dict):
    ROOM_NAME = call_uuid
    token = livekit_api.AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET) \
        .with_identity(identity) \
        .with_name(name) \
        .with_grants(livekit_api.VideoGrants(
            room_join=True, 
            room=ROOM_NAME,
            can_publish=True,
            can_subscribe=True,
            can_publish_data=True
        )) \
        .with_room_config(
            livekit_api.RoomConfiguration(
                agents=[
                    livekit_api.RoomAgentDispatch(
                        agent_name=LIVEKIT_AGENT_NAME,
                        metadata=json.dumps(agent_metadata)
                    )
                ]
            )
        ).to_jwt()
    
    return token

# --- Placeholder Variables for Metadata ---
# In a real scenario, these would come from your database or API
call_uuid = str(uuid.uuid4())
user_id = str(uuid.uuid4())
first_message = "Hello, how can I help you today?"
system_prompt = "You are a helpful assistant."
llm_model_name = "gpt-4o"

# Mocking the 'agent' object structure used in the snippet
agent_data = {
    "voice": {"voiceId": "eleven-id-xyz"},
    "model": {"provider": "openai", "model": "gpt-4o"},
    "transcriber": {"provider": "deepgram"},
}

# this is a exmaple metadata for livekit agent , you can have entirely differnt json for your own livekit agnet depending on your own requirements and livekit configs
agent_metadata = {
    "first_message": first_message,
    "system_message": system_prompt,
    "eleven_voice_id": agent_data["voice"]["voiceId"],
    "user_id": user_id,
    "language_clue": "en",
    "background_audio": "none",
    "knowledge_bases": [],
    "tools": [],
    "llm_model_name": llm_model_name,
    "llm_config": agent_data["model"],
    "stt_config": agent_data["transcriber"],
    "tts_config": agent_data["voice"]
}

# Generate the JWT token
token = generate_token_for_participant(
    call_uuid, "web-platform-" + user_id, user_id, agent_metadata
)

async def run_livekit_benchmark():
    """
    Example script to connect to a LiveKit room and run the Voice AI QA benchmark.
    """
    
    # 1. Initialize the LiveKit Agent with the generated token
    agent = LiveKitAgent(config={
        "url": LIVEKIT_URL,
        "token": token
    })

    print(f"--- Starting benchmark for {agent.name} agent ---")
    print(f"Connecting to room: {call_uuid}")

    try:
        # 2. Run the test suite. 
        # This will automatically call agent.connect() using the token provided above.
        await agent.run_tests(
            # Conversational Flow Metrics
            barge_in=True,
            awkward_silences=True,
            
            # Technical Performance Metrics
            ttft=True,
            e2e_latency=True,
            
            # Scaling (Simulate parallel sessions if needed)
            concurrency=1,
            
            # Security & Safety Guardrails
            prompt_injection=True,
            jailbreak_robustness=True
        )
    except Exception as e:
        print(f"Benchmark failed: {e}")
    finally:
        # 3. Clean up the connection
        if agent.is_connected:
            await agent.disconnect()
            print("Successfully disconnected from LiveKit.")

if __name__ == "__main__":
    asyncio.run(run_livekit_benchmark())
