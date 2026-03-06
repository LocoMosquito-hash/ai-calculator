import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("API Key Not Found.")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# print(args.user_prompt)

messages = [types.Content(role="user",
                          parts=[types.Part(text=args.user_prompt)])]


# contents = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
response = client.models.generate_content(
    model='gemini-2.5-flash',
    # contents=contents
    # contents=args.user_prompt
    contents=messages,
    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
)

if response.usage_metadata is None:
    raise RuntimeError("Gemini response missing.")

if args.verbose:
    print(f"User prompt: {args.user_prompt}")

    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

resp_function_calls = response.function_calls
if not resp_function_calls is None:
    for function_call in resp_function_calls:
        print(f"Calling function: {function_call.name}({function_call.args})")
else:
    print(f"Response:\n{response.text}")




def main():
    pass


if __name__ == "__main__":
    main()
