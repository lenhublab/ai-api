import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Test objective: Ensure that interaction information from the first round is extended into the interaction request for the second round, as the second-round interaction does not retrieve data from the context.

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url=os.environ.get('DEEPSEEK_BASE_URL', "https://api.deepseek.com")
)

# Round 1
messages = [{"role": "user", "content": "Which is the longest river in the world? "}]
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages
)

# append msg from Round 1 for Round 2
messages.append(response.choices[0].message)
print(f"Messages Round 1: {messages}\n")

# Round 2
messages.append({"role": "user", "content": "What about the second and third longest?"})
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages
)

messages.append(response.choices[0].message)
print(f"Messages Round 2: {messages}")
