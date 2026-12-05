import os
import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


def cosine_similarity(a, b):
    dot_a_b = np.dot(a, b)
    a_len = np.linalg.norm(a)
    b_len = np.linalg.norm(b)
    return dot_a_b / (a_len * b_len)



print(" last line is running ")