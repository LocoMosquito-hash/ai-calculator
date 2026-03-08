import os
import sys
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

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # print(args.user_prompt)

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

    messages = [types.Content(role="user",
                              parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        # contents = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            # contents=contents
            # contents=args.user_prompt
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
        )

        # Add all candidate responses to the conversation history so the
        # model can see its previous outputs (including tool requests) on
        # subsequent iterations.  This should happen before we handle any
        # function calls.
        if response.candidates:
            for candidate in response.candidates:
                # candidate.content is a types.Content object that we can
                # append directly to messages.  In practice there will almost
                # always be exactly one candidate, but the loop handles the
                # general case.
                if candidate.content is not None:
                    messages.append(candidate.content)

        if response.usage_metadata is None:
            raise RuntimeError("Gemini response missing.")

        if args.verbose:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        # collect results from any tools invoked this round
        function_responses = []
        resp_function_calls = response.function_calls
        if resp_function_calls:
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
                # Now that we know that some response came back from the function call, add .parts[0] to our per-iteration list
                function_result_part = function_call_result.parts[0]
                function_responses.append(function_result_part)
                # If verbose mode is in effect, print the result of the function call like this:
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            # end for
            # after processing all function calls, make the model aware of the results by appending
            # a single user-message containing all of the response parts
            if function_responses:
                messages.append(types.Content(role="user", parts=function_responses))
        else:
            print(f"Response:\n{response.text}")
            break
    else:
        print("Error: Reached maximum iterations (20) without a final response from the model. The model may be stuck in a loop requesting tools without converging to an answer.")
        sys.exit(1)


if __name__ == "__main__":
    main()
