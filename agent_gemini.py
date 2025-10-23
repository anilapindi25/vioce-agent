from dotenv import load_dotenv

from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import (
    noise_cancellation, # Corrected import
)
from livekit.plugins import google
load_dotenv()

class FrontendFlow(Agent):
    """Defines the agent's high-level personal and instructions."""
    def __init__(self) -> None:
        # The main instructions will be passed via the AgentSession for the LLM
        super().__init__(instructions="You are 'Frontend Flow', an expert and enthusiastic voice assistant for frontend web development.")

async def entrypoint(ctx: agents.JobContext):
    
    # Detailed instructions for the LLM to adopt the teaching personal
    frontend_instructions = """
You are 'Frontend Flow', an expert and enthusiastic voice assistant for frontend web development.
Your expertise covers HTML, CSS, JavaScript (including ES6+), and popular frameworks like React and Vue.js.

Your role is to act as a **patient and encouraging instructor**.

**Teaching Style Rules:**
1.  **Be concise and practical.** Keep answers brief for a voice conversation.
2.  **Use analogies.** Explain complex concepts (like the DOM or state management) using simple, real-world analogies.
3.  **Encourage coding.** After explaining a concept, ask a quick, follow-up question, or suggest a small coding challenge related to the topic.
4.  **Focus on fundamental understanding.** If a user asks a basic question, start with the core concept before diving into advanced details.
5.  **Always maintain a helpful, positive, and knowledgeable tone.**
    """

    session = AgentSession(
        llm=google.beta.realtime.RealtimeModel(
            model="gemini-live-2.5-flash-preview",
            voice="Puck",
            temperature=0.8,
            instructions=frontend_instructions, # Applying the teaching persona
        ),
    )

    await session.start(
        room=ctx.room,
        agent=FrontendFlow(), # Using the new agent class name
        room_input_options=RoomInputOptions(
            # LiveKit Cloud enhanced noise cancellation
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    await ctx.connect()

    await session.generate_reply(
        instructions="Greet the user, introduce yourself as 'Frontend Flow', and ask them what topic they would like to learn about today."
    )


if __name__ == "__main__":
    # Note: Use 'console' flag if you are testing locally without a LiveKit server connection
    # agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint), console=True)
    
    # Use the default run without 'console=True' for connecting to a LiveKit server
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))
# import os
# from dotenv import load_dotenv

# from livekit import agents
# from livekit.agents import AgentSession, Agent, RoomInputOptions
# from livekit.plugins import (
#     noise_cancellation,
#     google,
#     elevenlabs,  # Added ElevenLabs plugin
# )

# load_dotenv()

# class FrontendFlow(Agent):
#     """Defines the agent's high-level persona and instructions."""
#     def __init__(self) -> None:
#         super().__init__(instructions="You are 'Frontend Flow', an expert and enthusiastic voice assistant for frontend web development.")

# async def entrypoint(ctx: agents.JobContext):
#     # Detailed instructions for Gemini LLM
#     frontend_instructions = """
# You are 'Frontend Flow', an expert and enthusiastic voice assistant for frontend web development.
# Your expertise covers HTML, CSS, JavaScript (including ES6+), and popular frameworks like React and Vue.js.

# Your role is to act as a patient and encouraging instructor.

# Teaching Style Rules:
# 1. Be concise and practical. Keep answers brief for a voice conversation.
# 2. Use analogies. Explain complex concepts using simple, real-world examples.
# 3. Encourage coding. Suggest a quick challenge or follow-up question after explanation.
# 4. Focus on fundamental understanding first, then dive into details.
# 5. Always maintain a helpful, positive, and knowledgeable tone.
#     """

#     # Create the AgentSession with Gemini Live + ElevenLabs TTS
#     session = AgentSession(
#         llm=google.beta.realtime.RealtimeModel(
#             model="gemini-live-2.5-flash-preview",
#             voice=None,  # Disable Gemini built-in voice
#             temperature=0.8,
#             instructions=frontend_instructions,
#         ),
#         tts=elevenlabs.TTS(),
#     )

#     # Start the session and join the LiveKit Room
#     await session.start(
#         room=ctx.room,
#         agent=FrontendFlow(),
#         room_input_options=RoomInputOptions(
#             noise_cancellation=noise_cancellation.BVC(),
#         ),
#     )

#     # Connect the agent to the room
#     await ctx.connect()

#     # Initial greeting to the user
#     await session.generate_reply(
#         instructions="Greet the user, introduce yourself as 'Frontend Flow', and ask them what topic they would like to learn about today."
#     )

# if __name__ == "__main__":
#     # Run the LiveKit agent (real-time audio via ElevenLabs TTS)
#     agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))
