import chainlit as cl
from visionai_agent import rag_agent
from agents import Runner, set_tracing_disabled, InputGuardrailTripwireTriggered
set_tracing_disabled(True)
from model_setting import run
@cl.on_chat_start
async def on_chat_start():
    await cl.Message(
        content="Welcome to the VisionAIMind! How can I assist you today?"
    ).send()

@cl.step(type="thinking")
async def thinking():
    await cl.sleep(1)
    

@cl.on_message
async def main(message: cl.Message):
    user_input = message.content

    try:
        result = await Runner.run(
            rag_agent,
            input=user_input,
            run_config=run,
            
        )
        
        await thinking()
        
        await cl.Message(content=result.final_output).send()
    
    except InputGuardrailTripwireTriggered:
        await cl.Message(content="I am sorry, I can only answer questions related to VisionAIMind.").send()
