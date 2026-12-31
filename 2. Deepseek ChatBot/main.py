import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key= os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)


class ChatBot: #functions forget after they return so we created a class
    def __init__(self, model:str = "deepseek-flash", instructions:str = "You are a helpful assistant") -> None:
        self.model = model
        self.instructions = instructions
        self.history: list[dict[str, str]] = []

    def chat(self, prompt:str, temperature:float = 1) -> str:

        self.history.append({'role':'user', 'content': prompt})

        response = client.responses.create(
        model = self.model,
        instructions = self.instructions,
        input = self.history,
        temperature = temperature,
        top_p = 0.9,
        reasoning = {'effort':'none'},
        text = {'verbosity':'low'},
    )   
        self.history.append({'role':'assistant', 'content': response.output_text})
        return response.output_text

    def clear_history(self):
        del self.history

bot = ChatBot(
    model = "deepseek-flash",
    instructions="You are a helpful assistant for Ashutosh"
    )

while True:
    print("Assistant:", bot.chat(prompt=input("User: ")))


