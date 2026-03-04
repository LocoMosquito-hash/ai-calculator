import os
from dotenv import load_dotenv
from google import genai
import argparse

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("API Key Not Found.")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()
# print(args.user_prompt)

# contents = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
response = client.models.generate_content(
    model='gemini-2.5-flash',
    # contents=contents
    contents=args.user_prompt
)

if response.usage_metadata is None:
    raise RuntimeError("Gemini response missing.")

print(f"User prompt: {args.user_prompt}")

print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

print(f"Response:\n{response.text}")




def main():
    pass


if __name__ == "__main__":
    main()
