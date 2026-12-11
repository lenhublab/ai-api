import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# set your API key into env
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url=os.environ.get('DEEPSEEK_BASE_URL', "https://api.deepseek.com")
)

# search first news item, print title
prompt = (
    "Please access https://www.echojs.com/latest/0 and provide the title, original link, and submission time for the first item at the top of the page."
    "If you are unable to access the page, please state this clearly; do not make any guesses."
)

print(f"User>\t {prompt}\n")
print("Model (Streaming)> \n")

# DeepSeek Responses API uses tools deepseek_web_search / deepseek_read_url to access network.
response_stream = client.responses.create(
    model="deepseek-flash",
    reasoning={"effort": "none"},
    tools=[
        {"type": "deepseek_web_search"},
        {"type": "deepseek_read_url"},
    ],
    input=prompt,
    stream=True
)

# 实时处理流式事件增量输出
for event in response_stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)

print("\n")
