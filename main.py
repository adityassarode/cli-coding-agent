from google import genai 
from google.genai import types
import config 
import sys
from prompts import system_prompt
from call_functions import available_tools
# Initialize the client (automatically uses GEMINI_API_KEY)
client = genai.Client()

def main():
    try:
        if len(sys.argv) > 1:
            prompt = sys.argv[1]    
        else:
            print("Please provide a prompt as a command line argument.")
            sys.exit(1)
            

        chat = client.chats.create(
            model="gemini-3.5-flash-lite",
            config=types.GenerateContentConfig(
                tools=available_tools,
                system_instruction=system_prompt,
                automatic_function_calling=types.AutomaticFunctionCallingConfig(
                    maximum_remote_calls=20
                )
            ),
        )

        response = chat.send_message(prompt)
        

        verbose = False
        if sys.argv[-1] == "--verbose":
            verbose = True
        usage = response.usage_metadata
        if verbose:
            print(f"Prompt Tokens: {usage.prompt_token_count}, Response Tokens: {usage.candidates_token_count}, Total Tokens: {usage.total_token_count}")
        print("Response:", response.text)
    except Exception as e:
        print(f"An error occurred: {e}")
 
main()