"""from openai import OpenAI


from dotenv import load_dotenv

import os 

# import tools , map , run_tool function 
from tools import TOOLS,FUNCTION_NAME_TO_FUNCTION_MAP , run_tool
load_dotenv( override = True )

# server init
client = OpenAI( 
                base_url = os.getenv("BASE_URL"),
                api_key = os.getenv("API_KEY")
                )
# all context for llm 

#1. system prompt 
messages = [ {"role": "system",
              "content": "act as a humble llm model . answer in atleast 100 words "
              }]
while True:
    user_input = input("\n🧑 Rohit: ")
    
    messages.append( {
        "role": "user",
        "content": user_input
    })
    
    #send query to llm
    # response is in stream 
    # like water coming through the tank
    
    stream_data = client.chat.completions.create(
        model = os.getenv("MODEL"),
        messages = messages,
        
        stream = True 
    )
    
    llm_response = ""
    # iterating over the chunck
    print("🤖 Assistant: ",end="",flush=True )
    for ck in stream_data:
        if not ck.choices:
            continue
        data_pk = ck.choices[0].delta
        if data_pk.content:
            llm_response += data_pk.content
            print( data_pk.content , end="",flush=True)
    
    # saving the query answer
    messages.append({
        "role": "assistant",
        "content": llm_response
    })    
    """
    
from openai import OpenAI
from dotenv import load_dotenv
from tools import get_current_time, FUNCTION_NAME_TO_FUNCTION_MAP, TOOLS, run_tool
from log import log_print
from types import SimpleNamespace
import os
import time

load_dotenv(override=True)
client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))


def data_stream(chat_messages):
    llm_response = ""
    calls = {}
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=chat_messages,
        tools=TOOLS,
        stream=True,
    )
    print("Assistant: ", end="", flush=True)
    for ck in response:
        if not ck.choices:
            continue
        delta_packet = ck.choices[0].delta
        if delta_packet.content:
            print(delta_packet.content, end="", flush=True)
            llm_response += delta_packet.content

        # tool calling
        for tcall in (delta_packet.tool_calls or []):
            obj = calls.setdefault(
                tcall.index,
                SimpleNamespace(id=None, function=SimpleNamespace(name="", arguments="")),
            )

            if tcall.id:
                obj.id = tcall.id
            if tcall.function:
                if tcall.function.name:
                    obj.function.name += tcall.function.name
                if tcall.function.arguments:
                    obj.function.arguments += tcall.function.arguments

    print()  # Newline after streaming completes
    tools_call_list = [calls[key] for key in sorted(calls)]
    return tools_call_list, llm_response

