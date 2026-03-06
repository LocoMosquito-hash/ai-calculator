import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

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
        # print(f"Calling function: {function_call.name}({function_call.args})")
        function_call_result = call_function(function_call, verbose=args.verbose)
        # The types.Content object that we return from call_function should have a non-empty .parts list. If it doesn't, raise an exception.
        if function_call_result.parts is None or len(function_call_result.parts) == 0:
            raise RuntimeError("Function call result missing parts.")
        # We want to look at the .function_response property of the first item in the list of parts, i.e. .parts[0].function_response. It should be a FunctionResponse object. If it's somehow None, raise an exception.
        if function_call_result.parts[0].function_response is None:
            raise RuntimeError("Function call result missing function response.")
        # Finally, we need to check the .response field of the FunctionResponse object, i.e. .parts[0].function_response.response. This is where the actual function result will be. If it's None, raise an exception.
        if function_call_result.parts[0].function_response.response is None:
            raise RuntimeError("Function call result missing response.")
        #Now that we know that some response came back from the function call, add .parts[0] to a list of function results. We'll use that later
        function_result_part = function_call_result.parts[0]
        messages.append(types.Content(role="tool", parts=[function_result_part]))
        #If verbose mode is in effect, print the result of the function call like this:
        if args.verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
            
else:
    print(f"Response:\n{response.text}")




def main():
    pass


if __name__ == "__main__":
    main()
