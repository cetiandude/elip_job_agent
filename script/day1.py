from google import genai
from dotenv import load_dotenv
import os
from pathlib import Path
from pydantic import BaseModel

base_dir = Path(__file__).resolve().parent.parent

found = base_dir / ".env"
if found.exists():
    load_dotenv(found)
print("found .env:", found)
client = genai.Client()

Model = "gemini-3.5-flash-lite"

"""
interaction = client.interactions.create(
    model = Model,
    input = "what role can I apply for if i have a financial master degree",   
    system_instruction="You are a career assistant that helps finance students find jobs. answer in strict 3 bulltet points ",

)
"""
#print(interaction.output_text)
#print(interaction.usage)
#print(interaction)
"""
# server side history

first = client.interactions.create(
    model = Model,
    input = "I want quant job Role in bangalore"
)
print(first.steps[1])
second = client.interactions.create(
    model = Model,
    input = "do you know where i want the quant job role?",
    previous_interaction_id=first.id
)
print(second.output_text)
"""
"""
# client side history

history =[{"type":"user_input","content":[{"type":"text","text":"I want a quant role in bangalore"}]}]
first = client.interactions.create(
    model = Model,
    store = False,
    input=history
)
for step in first.steps:
    history.append(step.model_dump())
history.append({"type":"user_input","content":[{"type":"text","text":"which city i mentioned for the quant role?"}]})
second = client.interactions.create(
    model = Model,
    store = False,
    input = history
)
print(second.output_text)

"""
#chart bot

system_instruction = "Be a helpfull assistant for find jobs in finance domain"
previous_message =None
while True:
    user_input = input("client: ")
    if user_input.lower() in {"exit", "quit"}:
        break
    interaction = client.interactions.create(
        model = Model,
        system_instruction = system_instruction,
        input = user_input,
        previous_interaction_id=previous_message
    )
    previous_message = interaction.id
    print("agent:", interaction.output_text)    
    print("usage:", interaction.usage)
