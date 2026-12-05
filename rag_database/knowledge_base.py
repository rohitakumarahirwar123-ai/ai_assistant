import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from openai import OpenAI 
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP , run_tool
from types import SimpleNamespace
from code_snippets.cosine_similarity import  cosine_similarity
from code_snippets.embedding import get_embeeding 
import os 




load_dotenv()

client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)


# MAKE A KNOWLEDGE BASE FOR THE DOCUMNENTS
documents = []

# load the file with content
def load_documents(folder):
    
    for file_name in sorted(os.listdir(folder)):
        
        # safety net (right now only working with .txt)
        if not file_name.endswith(".txt"):
            continue

        # path 
        path = os.path.join(folder,file_name)
        
        # make it reading mode
        with open(path , "r", encoding="UTF-8") as f:
            # save in reading mode
            documents.append({
                "source": file_name,
                "content": f.read()
            })


# generate the embedding
def documents_embeding(documents):
    for document in documents:
        content_to_convert = document["content"]
        # take embedding through the help of the code_snippets.embedding.get_embedding
        vector = get_embeeding(content_to_convert)    
        document["vector"] = vector


# find relevant document
# need db and query
# for finding the similarity need three things
# query and database
# needed query

def find_relevant_documents(query , documents , top_k= 3):
    document_similarity_db = []
    # covert the query in embedding
    query_embedding = get_embeeding(query)
    # turn by turn compare the similarity 
    for document in documents:
        document_vector = document["vector"]
        similarity_score = cosine_similarity(query_embedding, document_vector)
        
        document_similarity_db.append({
            "source": document["source"],
            "content": document["content"],
            "score": similarity_score,
            
            
        })
    document_similarity_db.sort(key=lambda re :re["score"], reverse=True)
    return document_similarity_db[:top_k]


load_documents(os.getenv("RAW_DATA"))
documents_embeding(documents)
user_input = input("Enter-query: ")
results = find_relevant_documents(user_input,documents)
for result in results:
    print(result["score"])
    print(result["source"])
    print(result["content"])
