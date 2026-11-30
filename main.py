from google import genai 
from google.genai import types
import config 
import sys
from prompts import system_prompt
# Initialize the client (automatically uses GEMINI_API_KEY)
client = genai.Client()

def main():
    if len(sys.argv) > 1:
        prompt = sys.argv[1]    
    else:
        print("Please provide a prompt as a command line argument.")
        sys.exit(1)
        

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
        system_instruction=system_prompt
    ),
    )

    verbose = False
    if sys.argv[-1] == "--verbose":
        verbose = True
    usage = response.usage_metadata
    if verbose:
        print(f"Prompt Tokens: {usage.prompt_token_count}, Response Tokens: {usage.candidates_token_count}, Total Tokens: {usage.total_token_count}")
    print(response.text)

main()