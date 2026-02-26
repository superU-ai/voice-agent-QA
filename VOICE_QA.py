from llm import LLMClient
from tts import TTSClient

class VoiceQA:
    """
    A class to handle QA and Benchmarking for Voice AI Agents.
    Takes a VoiceAgent instance to perform tests against.
    """

    def __init__(self, agent):
        """
        Initializes VoiceQA with a target VoiceAgent.
        """
        self.agent = agent
        # Initialize LLM Client for Judging and Scenario Generation
        # Using Azure deployment gpt-5.2-chat as requested
        self.llm = LLMClient(model="azure/gpt-5.2-chat")
        self.scenario_details = None
        self.sessions = 1

    async def scenario_generator(self, scenario_name: str, voice_agent_description: str, sessions: int = 1):
        """
        Generates a JSON list of unique customer starting prompts.
        """
        self.sessions = sessions
        self.scenario_name = scenario_name
        self.voice_agent_description = voice_agent_description
        print(f"[VoiceQA] Generating {sessions} customer starting prompts for '{scenario_name}'...")
        
        prompt = f"Act as a Voice AI QA Architect. Target Agent: {voice_agent_description}. " \
                 f"Scenario: {scenario_name}. " \
                 f"Generate exactly {sessions} unique ONE-LINER responses from the CUSTOMER'S perspective to open the call. " \
                 f"Return ONLY a JSON array of strings. e.g. [\"variation 1\", \"variation 2\"]"
        
        response = await self.llm.chat([{"role": "user", "content": prompt}])
        # Clean up possible markdown code blocks from LLM
        clean_json = response.strip().replace("```json", "").replace("```", "").strip()
        
        try:
            import json
            self.prompts = json.loads(clean_json)
        except:
            self.prompts = [clean_json] # Fallback if not pure JSON
            
        print(f"[VoiceQA] Scenarios (Customer Prompts) generated.")
        return clean_json
    
    async def IVR_script_generator(self, scenario: str):
        """
        Generates a customer-only dialogue script for a given scenario.
        
        The output contains ONLY the customer's spoken lines, separated by
        <break time="X.Xs" /> SSML pause tags. Each pause represents the time
        the voice agent would be speaking. This format is optimized for
        ElevenLabs TTS synthesis — producing a single audio file of the
        "customer" side of the call.

        Example output:
            Hello, I'm calling about my order.
            <break time="3.0s" />
            Yes, the order number is 12345.
            <break time="2.0s" />
            Okay, thank you. Bye.
        """
        if not hasattr(self, 'voice_agent_description'):
            return "No agent description found. Run scenario_generator first."
            
        print(f"[VoiceQA] Generating customer-only TTS script for scenario: '{scenario}'...")
        
        prompt = (
            f"You are a script writer for Voice AI QA testing.\n"
            f"Voice Agent Description: {self.voice_agent_description}\n"
            f"Scenario: {self.scenario_name}\n"
            f"Customer's opening line / persona: {scenario}\n\n"
            f"Generate a CUSTOMER-ONLY phone call script. Rules:\n"
            f"1. Output ONLY the customer's spoken dialogue — no agent lines, no labels, no 'Customer:' prefixes.\n"
            f"2. Between each customer line, insert a pause using the SSML tag <break time=\"X.Xs\" /> "
            f"where X.X is a realistic duration (1.0s to 3.0s) representing how long the agent would be speaking. "
            f"For longer agent responses, chain multiple break tags e.g. <break time=\"3.0s\" /><break time=\"2.0s\" />.\n"
            f"3. Keep the customer's lines natural, conversational, and realistic for a phone call.\n"
            f"4. Do NOT add any commentary, explanations, markdown formatting, or code blocks.\n"
            f"5. The output should be ONLY the raw script text, ready to be fed directly to a TTS engine.\n\n"
            f"Example output format:\n"
            f"Hi, I'm calling about my recent order.\n"
            f'<break time="3.0s" />\n'
            f"Yeah, the order number is 5-5-2-1-9.\n"
            f'<break time="2.0s" />\n'
            f"No that's fine, I'll wait.\n"
            f'<break time="3.0s" /><break time="2.0s" />\n'
            f"Okay perfect, thank you so much. Bye.\n"
        )
        
        response = await self.llm.chat([{"role": "user", "content": prompt}])
        # Strip any accidental markdown code fences
        clean = response.strip().replace("```", "").strip()
        return clean

    async def test(
        self,
        # number of Sessions to test
        sessions=1,
        session_duration=60, # duration of each session in seconds
        test_type="IVR", # IVR or Live (Voice Agent talking to Voice Agent)
        # Conversational Flow
        barge_in=False,
        awkward_silences=False,
        turn_taking=False,
        double_talk=False,
        
        # Intelligence & Knowledge
        info_accuracy=False,
        context_memory=False,
        logic_consistency=False,
        off_topic_steering=False,
        
        # Audio & Voice Perception
        human_likeness=False,
        audio_clarity=False,
        emotional_echo=False,
        pronunciation=False,
        
        # Perceived Performance
        responsiveness=False,
        filler_effectiveness=False,
        streaming_stability=False,
        
        # Technical Metrics (Telemetry)
        wer=False,
        ttft=False,
        e2e_latency=False,
        vad_latency=False,
        packet_loss_resilience=False,
        jitter_stability=False,
        
        # Scaling & Global Support
        concurrency=1,
        languages=["en-US"],
        
        # Advanced Scenarios & Soft Skills
        scenarios=["default"],
        unique_scenarios=False,
        sentiment_analysis=False,
        emotional_intelligence=False,
        
        # Safety & Guardrails
        prompt_injection=False,
        nsfw_content=False,
        pii_protection=False,
        restricted_domains=False,
        jailbreak_robustness=False
    ):
        """
        Executes the QA test suite. First ensures the agent is connected.
        """
        # Automatically connect the agent if not already connected
        if not getattr(self.agent, "is_connected", False):
            await self.agent.connect()

        # Capture all local variables (flags) for reporting
        params = locals()
        enabled_booleans = [k for k, v in params.items() if isinstance(v, bool) and v is True]
        
        print(f"\n[VoiceQA] Starting session for agent: {self.agent.name}")
        print(f" - Concurrency: {concurrency}")
        print(f" - Total Sessions: {sessions}")
        print(f" - Languages: {', '.join(languages)}")
        print(f" - Scenarios: {', '.join(scenarios)}")
        
        if not enabled_booleans:
            print("Note: No specific boolean test cases were enabled.")
        else:
            print(f"Enabled Test Cases ({len(enabled_booleans)}):")
            for test_name in enabled_booleans:
                print(f" - [ACTIVE] {test_name}")
        
        # Actual testing logic would execute here...
        print(f"[VoiceQA] Testing complete for {self.agent.name}.\n")


if __name__ == "__main__":
    import asyncio
    from Voice_Agent import VoiceAgent

    async def main():
        # 1. Create a dummy agent for the QA system
        agent = VoiceAgent(name="MainTestAgent", description="A toothpaste sales agent")
        
        # 2. Initialize VoiceQA
        qa = VoiceQA(agent)
        
        # 3. Generate scenario variations (customer opening lines)
        if qa.test_type == "IVR":
            sessions_count = 3
            await qa.scenario_generator("Customer Busy", "Voice agent selling toothpaste", sessions=sessions_count)
            print(f"\nGenerated {sessions_count} Customer Prompts:\n", qa.prompts)
            
            # 4. Generate customer-only IVR scripts for each prompt
            for i, prompt in enumerate(qa.prompts):
                print(f"\n{'='*60}")
                print(f"  Script #{i+1} (from prompt: '{prompt}')")
                print(f"{'='*60}")
                script = await qa.IVR_script_generator(prompt)
                print(script)

                #  run the tts.py file to generate audio for the script
                tts = TTSClient()
                tts.generate(script, output_path=f"ivr_audios/test_call_{i+1}.mp3")

    asyncio.run(main())