from email import message
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from call_function import available_functions, call_function
from config import MAX_ITERATIONS
from prompts import system_prompt

def main():
    # genai stufs
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("do you have a key?")
    client = genai.Client(api_key=api_key)

    # argparse stuff
    parser = argparse.ArgumentParser(description="AI Agent")
    parser.add_argument("prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # model calls
    prompt = args.prompt

    # creates a list of passed prompt arguments
    # parts is just the different types of input/output the model can handle. E.g. Image, Text, Function Calls, etc (read the docs).
    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]


    for loop_count in range(MAX_ITERATIONS):
      response = client.models.generate_content(
          model="gemini-2.5-flash", 
          contents=messages,
          config=types.GenerateContentConfig(tools=[available_functions],
          
          # I have a feeling that is should set the temperature not at 0 but it's ok for now.
          system_instruction=system_prompt, temperature=0)
      )

      # response prints
      if (response.usage_metadata is None):
          raise RuntimeError("Failed API Request")

      # what does this do? something about previous responses?
      if response.candidates:
        for candidate in response.candidates:
          messages.append(candidate.content)

      # if verbose is included in the command, print everything
      if args.verbose:
          print(f"User prompt: {prompt}")
          print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
          print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

      # execute functions or not - depends on whether they exist
      if response.function_calls:
        function_responses = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, args.verbose)

            # check for None values
            if function_call_result.parts is None:
                raise Exception
            if function_call_result.parts[0].function_response is None:
                raise Exception
            if function_call_result.parts[0].function_response.response is None:
                raise Exception

            # save results to function_results list
            function_responses.append(function_call_result.parts[0])

            if args.verbose:
              print(f"-> {function_call_result.parts[0].function_response.response}")

        messages.append(types.Content(role="user", parts=function_responses))

        # check if last iteration and still no final response
        if loop_count >= MAX_ITERATIONS -1:
          sys.exit(1)
      else:
          print(f"Final Response: \n {response.text}" )
          break


if __name__ == "__main__":
    main()
