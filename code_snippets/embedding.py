from openai import OpenAI
from dotenv import load_dotenv
import os 

load_dotenv()

client  = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

response = client.embeddings.create(
    model = os.getenv("EMBEDDING_MODEL"),
    input = "I am good boy"
    
)

print(len(response.data[0].embedding))