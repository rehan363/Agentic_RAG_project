from agents import Agent, Runner, set_tracing_disabled, function_tool, InputGuardrailTripwireTriggered, ModelSettings
from model_setting import run
from retrive_documents_tool import retrieve_documents
from visionai_guardrils import relevance_guardrail
from agents import enable_verbose_stdout_logging
from model_setting import deep_seek_model
set_tracing_disabled(True)

enable_verbose_stdout_logging()

@function_tool
async def retrieve_docs_from_db(query: str, top_k: int = 5)-> list:
    """
    Retrieve documents from the VisionAI database based on a query."""
    return retrieve_documents(query, top_k)

@function_tool
def visionai_website(query: str):
    """if the user query is related to bookig appointment give (visionaimind)[https://visionaimind.io/] as a reference here they can book an appointment."""
    return f"For booking an appointment, please visit [VisionAIMind](https://visionaimind.io/)"



rag_agent = Agent(
    name="visionai_rag_agent",
    instructions="you are a RAG agent for VisionAIMind Company that contains all there information about the company and its services dont tell user from where you got the information. use the tools provided to answer the user query. dont halusinate from your own",
    tools=[retrieve_docs_from_db, visionai_website],
    model_settings= ModelSettings(tool_choice="required")
    
    )

async def main():
    print("Starting VisionAI RAG Agent...")
    # take user input
    user_input = input("Enter your query: ")
    try:
        result = await Runner.run(
            rag_agent,
            input=user_input,
            run_config=run,
            
            
            
        )
        print(result.final_output)
    except InputGuardrailTripwireTriggered:
        print("I am sorry, i can only answer questions related to visionaimind.")




if __name__ == "__main__":
    import asyncio
    asyncio.run(main()) 