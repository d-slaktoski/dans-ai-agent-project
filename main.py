import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()



def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError ("environment/key not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    MAX_ITERS = 20

    for _ in range(MAX_ITERS):
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=messages, 
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
            )

        if response.candidates:
            for c in response.candidates:
                if c.content:
                    messages.append(c.content)

        if response.usage_metadata is None:
            raise RuntimeError ("failed API request")
    
        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
        function_results = []

        if response.function_calls:
            for call in response.function_calls:
                function_call_result = call_function(call, verbose=args.verbose)
            
                if not function_call_result.parts:
                    raise Exception("call_function returned no parts")
            
                part0 = function_call_result.parts[0]

                if part0.function_response is None:
                    raise Exception("missing function_response")
            
                if part0.function_response.response is None:
                    raise Exception("missing function_response.response")
            
                function_results.append(part0)
                
                if args.verbose:
                    print(f"-> {part0.function_response.response}")
       
            messages.append(types.Content(role="user", parts=function_results))
            continue

        print("Final response:")
        print(response.text)
        break
    
    else:
        print(f"Error: reached {MAX_ITERS} iterations without a final response")
        raise SystemExit(1)

   

if __name__ == "__main__":
    main()
