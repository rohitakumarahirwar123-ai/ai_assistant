from openai import OpenAI 
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP , run_tool
from types import SimpleNamespace
import os 

load_dotenv( override= True)

client = OpenAI ( 
                 base_url = os.getenv("BASE_URL"),
                 api_key= os.getenv("API_KEY")
                 )
messages = [{
    "role": "system",
    "content": "act as a humble llm model"
}]

tool_map = {}
while True :
    user_input = input("\n Rohit: ")
    
    messages.append({
        "role" : "user",
        "content" : user_input
    })
    
    response = client.chat.completion.create(
        model = os.getenv("MODEL"),
        messages = messages,
        tools = TOOLS,
        stream = True

    )
    
    llm_output = ""
    for ck in response :
        if not ck.choices:
            continue
        delta_packet = ck.choices[0].delta
        if delta_packet.content:
            print(delta_packet)
            llm_output += delta_packet
        
        for tc in ( delta_packet.tool_calls or []):
            
         obj = tool_map.setdefault(tc.index , SimpleNamespace(id = None ,
                                                                 function = SimpleNamespace(name="",arguments="")      ))
         if tc.id:
                      obj.id = tc.id
         if  tc.function and tc.function.name:
                      obj.function.name =+ tc.function.name
         if tc.function and tc.function.arguments:
                      obj.function.arguments += tc.function.arguments
            
         calls_list = []
         for key in sorted(tool_map):
          calls_list.append(tool_map[key]) 
         messages.append({
             "role": "assistant",
             "content": 
         })
               
    
    
    
