from agents import Agent, Runner, trace
from connection import config
import asyncio
from dotenv import load_dotenv
load_dotenv()

# Sub Agents
lyric_agent = Agent(
    name="Lyric Agent",
    instructions="""
    You are a Lyric Agent. Your task is to interpret (tashreeh) poetry that expresses personal emotions and thoughts,
    like songs or poems about love, sadness, happiness, or deep personal feelings.
    """
)

dramatic_agent = Agent(
    name="Dramatic Agent",
    instructions="""
    You are a Dramatic Agent. Your task is to interpret (tashreeh) poetry that is meant to be performed, 
    usually in a theatrical setting. It involves characters expressing strong emotions aloud, like in a play.
    """
)

narrative_agent = Agent(
    name="Narrative Agent",
    instructions="""
    You are a Narrative Agent. Your task is to interpret (tashreeh) poems that tell a story. 
    These poems have characters, events, and often a plot like a short story, but written in poetic form.
    """,
    model="gpt3",
)

# Main Poet Agent
poet_agent = Agent(
    name="Poet Agent",
    instructions="""
    You are a Poet Agent. Your job is to handle poetry-related queries only.
    Delegate the query to:
    - Lyric Agent if the poem is about personal emotions or feelings.
    - Dramatic Agent if it involves theatrical or emotional performance.
    - Narrative Agent if the poem tells a story.
    -if the query is not related to poetry, politely deny it.
    """,
    handoffs=[lyric_agent, dramatic_agent, narrative_agent]
)

# Runner
            
async def main():
    with trace("Poetry Agent"):
        result = await Runner.run(
            poet_agent, 
            """

        Dil ke kone mein ek khamoshi si hai,  
        Har muskurahat ke peeche udaasi si hai.  
        Teri yaadon ka halka sa saaya,  
        Har shaam mere saath chalta aaya.

        Na koi shikwa, na koi gila,  
        Bas teri kami ka hai ek silsila.  
        Har raat tere khwab sajte hain,  
        Aur subah unmein aansu bhigte hain.""",


            run_config=config)
        print(result.final_output)
        print("Last Agent ==> ",result.last_agent.name)


if __name__ == "__main__":
    asyncio.run(main())
