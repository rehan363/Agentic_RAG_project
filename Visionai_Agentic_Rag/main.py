from model_setting import deep_seek_model
from agents import OpenAIChatCompletionsModel
from agents import Agent, Runner, set_tracing_disabled, function_tool, InputGuardrailTripwireTriggered
set_tracing_disabled(True)

agent = Agent(
    name="assistant",
    instructions="You are a helpful assistant that answers questions based on the provided tools.",
    model=deep_seek_model,
)

result = Runner.run_sync(agent,
                    input="What is the capital of France?")
print(result.final_output) 