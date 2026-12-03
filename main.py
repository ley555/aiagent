import argparse
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions
import json
from call_function import call_function

def main():
    print("Hello from aiagent!")

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("no api key")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
# Now we can access `args.user_prompt` 
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    if args.verbose:
        print(f"User prompt:{args.user_prompt}")

    generate_content(client,messages,args.verbose)

MAX_ITERATIONS = 20
def generate_content(client: OpenAI, messages:list,verbose:bool) -> None:
    for _ in range(MAX_ITERATIONS): 
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            temperature=0,
            tools=available_functions,
        )
        if response.usage is None:
            raise RuntimeError("no usage")
        if verbose:
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        print("Response:")
        message=response.choices[0].message
        messages.append(message)

        if message.tool_calls:       
            for tool_call in message.tool_calls:
                result_message=call_function(tool_call,verbose=verbose)
                if verbose:
                    print(f"-> {result_message['content']}")
                messages.append(result_message)
        else:
            print(message.content)
            return
    print(
        f"Error: agent did not produce a final response within "
        f"{MAX_ITERATIONS} iterations."
    )
    sys.exit(1)
if __name__ == "__main__":
    main()
