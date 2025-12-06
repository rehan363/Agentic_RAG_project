from pydantic import BaseModel, Field
from agents import Agent, Runner, set_tracing_disabled, input_guardrail, RunContextWrapper, TResponseInputItem, GuardrailFunctionOutput
set_tracing_disabled(True)
from model_setting import run

# defining the output type for the relevancy checker agent

class ReleventOutput(BaseModel):
    is_relevent: bool
    reason: str

#creating the relevancy checker agent
guardrail_agent = Agent(
    name="relevancy_checker",
    instructions="You are an expert relevancy checker. your task is to check the user" \
    "and classify the user query. if the query is relevent to the VisionAIMind as its a company return True" \
    "and the reason why it is relevent. If the query is not relevent, return False and the reason why it is not relevent.",
    output_type=ReleventOutput,
)

#defining the input guardril funnction

@input_guardrail
async def relevance_guardrail(
    ctx: RunContextWrapper, agent: Agent, input: str | list[TResponseInputItem]) -> GuardrailFunctionOutput:
    result = await Runner.run(
        guardrail_agent,
        input,
        context=ctx.context,
        run_config=run,
    )

    return GuardrailFunctionOutput(
        output_info= result.final_output,
        tripwire_triggered= not result.final_output.is_relevent,
    )



    