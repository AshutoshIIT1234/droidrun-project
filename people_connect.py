import asyncio
import os
from dotenv import load_dotenv
from llama_index.llms.openai import OpenAI
from droidrun import DroidAgent, AdbTools

load_dotenv()

async def main():
    # 1. Use OpenAI class with OpenRouter configuration
    print("Initializing LLM...")
    llm = OpenAI(
        model="gpt-4o-mini", 
        api_key=os.getenv("OPENROUTER_API_KEY"),
        api_base="https://openrouter.ai/api/v1",
        context_window=128000
    )

    # 2. Setup the tools to communicate with your Android device
    tools = AdbTools()
    
    portfolio_link = "https://www.linkedin.com/in/ashutosh-kumar-tripathi-926308237/"

    goal = f"""
Navigate to the LinkedIn app. Your objective is to find and connect with 3 People at Droidrun or Microsoft with a personalized note.

Step 1: Search 
Use the LinkedIn search bar to search for 'Droidrun'," Microsoft". 
Filter the results by 'People' if the app doesn't do so automatically.

Step 2: Profile Selection & Data Extraction 
For the first 3 search results:
- Click on the profile to view details.
- Vision Task: Look at the screen and extract the person's First Name.
- Check if a 'Connect' button is visible. If you see 'Message' (indicating you are already connected), skip to the next person.

Step 3: Personalized Outreach
- Click 'Connect'.
- If a popup appears, select 'Add a note'.
- Reasoning Task: Construct a message using the extracted name: 'Hi [Name], I am a student at IIT Patna. I am deeply interested in Product Management at Google and would love to connect and share my portfolio: {portfolio_link}.'
- Click 'Send'.

Step 4: Error Handling 
If you encounter a 'Weekly Connection Limit' or a 'Premium' advertisement, click the 'X' or 'Dismiss' button and move to the next result.

Success Criteria: Stop once you have successfully sent 3 connection requests with notes.
"""

    # 3. Initialize the Agent
    print("Initializing DroidAgent...")
    # We pass the loaded 'llm' instance directly
    agent = DroidAgent(
        goal=goal,
        llms=llm,
        tools=tools
    )

    print("Agent initialized with OpenRouter. Starting task...")
    await agent.run()

if __name__ == "__main__":
    asyncio.run(main())