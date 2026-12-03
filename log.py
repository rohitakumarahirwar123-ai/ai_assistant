def log_print(log):
    print(f"   *\033[30m {log}  \033[0m")
    

log_print("hlo rohit")
"""

 for ck in response:
           

            if not ck.choices:
                continue

            delta_packet = ck.choices[0].delta

          
            if delta_packet.content:
                print(delta_packet.content, end="", flush=True)
                llm_output += delta_packet.content

            
            for tc in (delta_packet.tool_calls or []):
                obj = tool_map.setdefault(
                    tc.index,
                    SimpleNamespace(
                        id=None,
                        function=SimpleNamespace(name="", arguments=""),
                    ),
                )
                if tc.id:
                    obj.id = tc.id
                if tc.function and tc.function.name:
                    obj.function.name += tc.function.name
                if tc.function and tc.function.arguments:
                    obj.function.arguments += tc.function.arguments

        print()  # Newline after stream finishes

        # Build calls_list AFTER the stream completes
        for key in sorted(tool_map):
            calls_list.append(tool_map[key])

        # If no tools were called, save final answer and exit the step loop
        if len(calls_list) == 0:
            messages.append({"role": "assistant", "content": llm_output})
            break

       
        messages.append({   
            "role": "assistant",
            "content": llm_output or None,
            "tool_calls": [
                {
                    "id": tc.id,
                    "type": "function",
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments,
                    },
                }
              
            ],
        })

        # Execute each tool and append its output
        for tool_call in calls_list:
            log_print(f"step: {step}")
            log_print(f"tool_called: {tool_call}")
            result = run_tool(tool_call)
"""