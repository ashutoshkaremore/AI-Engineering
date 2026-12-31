import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)
user_input = input("User: ")

response = client.responses.create(
    model = "gpt-6-luna",
    instructions = "You are a helpful assistant",
    input = user_input,
    temperature = 1.2,
    top_p = 0.9,
    reasoning = {'effort':'none'},
    text = {'verbosity':'low'},
)

print('Assistant: ',response.output_text )