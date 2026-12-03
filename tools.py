from datetime import datetime  
import requests 
from log import log_print
import json 

# time function 
# it return time in beautify mode
def get_current_time():
    log_print("Time api is called ")
    return datetime.now().strftime("%Y-%m-%d  %H-%M-%S")


# weather api 
# return the weather of given city

def get_city_weather( city ):
    try:
        log_print("Time api is called : ")
        url = f"https://wttr.in/{city}/?format=3"
        city_weather = requests.get(url,timeout=10)
        log_print("Time api is succesfull ")
        return city_weather.text
    
    except Exception as e:
        log_print(f"Time api failed  {e}" )
        return f"Error: while finding weather of city {city}"
   

def get_motivation_quotes(mode: str="random" ):
    try:
        log_print("quote  api is called : ")
        url = f"https://zenquotes.io/api/{mode}"
        response = requests.get(url,timeout=10 )
        log_print("quote  api is successful  : ")
        return response.json()[0]["q"]
    except Exception as e:
        log_print("quote  api is unsuccessful  : ")
        return f"Error: while finding the motivation quote {e}"
def get_city_name():
    return "Indore"


# ALL Tools 
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Find the current time and return the formatted current time.",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_city_weather",
            "description": "Find the weather for a given city and return it as text.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The name of the city to check the weather for.",
                    }
                },
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_motivational_quotes",
            "description": "Returns motivational quotes.",
            "parameters": {
                "type": "object",
                "properties": {
                    "mode": {
                        "type": "string",
                        "enum": ["quotes", "today", "random"],
                        "description": "quotes = list of quotes, today = quote of the day, random = a random quote",
                    }
                },
                "required": ["mode"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_city_name",
            "description": (
                "Returns the user's city name. Use this only if asked "
                "'what is my city name', 'what is the weather of my city', or "
                "'where do I live' when no city name is provided."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
]


FUNCTION_NAME_TO_FUNCTION_MAP ={
    "get_current_time": get_current_time,
    "get_city_weather": get_city_weather,
    "get_motivational_quotes": get_motivation_quotes,
    "get_city_name": get_city_name


}


def run_tool(tool_call):
                
                func_name = tool_call.function.name
                func_argu = json.loads(tool_call.function.arguments or "{}")
                log_print(f"FUNCTION: {func_name}")
                print(f"ARGUMENTS: {func_argu}")
                                           
                fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
                log_print(f"api is called:  {fn}" )
                
                result = fn(**func_argu)
                return result 