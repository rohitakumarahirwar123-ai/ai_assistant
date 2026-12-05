from openai import OpenAI
from dotenv import load_dotenv
import os 

load_dotenv()

client  = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)



def get_embeeding(query):
    response = client.embeddings.create(
    model = os.getenv("EMBEDDING_MODEL"),
    input = query
    
    
     )
    
    result =  response.data[0].embedding
    return result
    
text = "rohit is good boy "

get_embeeding(text)
    