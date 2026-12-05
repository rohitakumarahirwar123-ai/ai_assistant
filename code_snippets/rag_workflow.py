from openai import OpenAI
from dotenv import load_dotenv
import os 

load_dotenv()

client  = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

# take a document folder 
# convert the embedding of the file
# find the cosine similarity b/w the
# user query and embedding
def load_document(folder):
    documents = []
    for file in sorted(os.listdir(folder)):
        if not file.endswith("txt"):
            continue
        path = os.path.join(folder,file)
        
        # read the file from the path
        with open(path, "r", encoding="UTF-8") as f:
            documents.append({
                "source"
            })
            
    
# information get blurry , and inaccurate and because it all file generated one embedding
# load_documents again and again , what if we need to load again and again everytime agent knowledge base added 
# fix futute
# and their is limit to add a context (what if vector is very much bigger)
