
from openai import OpenAI
from dotenv import load_dotenv

# Load the API key from the .env file
load_dotenv()

# Connect to OpenAI
client = OpenAI()

try:
    # Send a small test request
    response = client.responses.create(
        model="gpt-6.2-astra",
        input="Explain in one sentence what a Vision Transformer is."
    )

    # Display the AI response
    print("\nAPI connection successful!")
    print("AI response:")
    print(response.output_text)

except Exception as error:
    print("\nSomething went wrong:")
    print(error)
