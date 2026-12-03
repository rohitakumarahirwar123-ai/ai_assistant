from openai import OpenAI
from dotenv import load_dotenv
from tools import get_current_time, FUNCTION_NAME_TO_FUNCTION_MAP, TOOLS, run_tool
from data_stream import data_stream
from build_tool_payload import build_tools_call_payload
from log import log_print
from types import SimpleNamespace
import os
import time

load_dotenv(override=True)
client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))

messages = [{"role": "system", "content": "Act as a Technical person and Serious."}]

# safety net
MAX_STEPS = int(os.getenv("MAX_STEPS", 5))





while True:
    user_input = input("\nROHIT: ")
    if user_input.lower() in ["break", "exit", "bye", "bye-bye", "clear", "close"]:
        break

    messages.append({"role": "user", "content": user_input})
    start = time.perf_counter()

    try:
        for step in range(MAX_STEPS):
            # Call once and unpack the tuple
            tools_call_list, llm_response = data_stream(messages)

            assistant_message = {
                "role": "assistant",
                "content": llm_response or None,
            }
            if tools_call_list:
                assistant_message["tool_calls"] = build_tools_call_payload(tools_call_list)

            messages.append(assistant_message)

            if not tools_call_list:
                break

            for tool_call in tools_call_list:
                result = run_tool(tool_call)
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result),
                })

        end_time = time.perf_counter()
        print(f"Time: {(end_time - start) / 60:.4f} min")

    except Exception as e:
        print(f"\nResponse stopped : {e}", flush=True)