import os
import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def get_embedding(text):
    response = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=text
    )
    return response.data[0].embedding

def cosine_similarity(a, b):
    dot_a_b = np.dot(a, b)
    a_len = np.linalg.norm(a)
    b_len = np.linalg.norm(b)
    return dot_a_b / (a_len * b_len)

text1 = "CPP is good language"
text2 = "c++ is high level language"
text3 = "rohit is good boy"
text4 = "rohit eating mangoes at river bank "
text5 = " he is at the bank "

a_embed = get_embedding(text1)
b_embed = get_embedding(text2)

c_embed = get_embedding(text4)
d_embed = get_embedding(text5)

# Get the cosine similarity
similarity12 = cosine_similarity(a_embed, b_embed)
similarity45 = cosine_similarity(c_embed, d_embed)

print(f"Cosine similarity b/w a and b: {similarity12}")
print(f"Cosine similarity between c & d: {similarity45}")