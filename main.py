import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

# Sample order database
orders = {
    "A123": {
        "status": "Shipped",
        "delivery": "15 December 2026"
    },
    "B456": {
        "status": "Processing",
        "delivery": "18 December 2026"
    },
    "C789": {
        "status": "Delivered",
        "delivery": "10 December 2026"
    }
}


# Tool function
def lookup_order_status(order_id: str) -> dict:

    order = orders.get(order_id)

    if order:
        return {
            "order_id": order_id,
            "status": order["status"],
            "expected_delivery": order["delivery"]
        }

    return {
        "order_id": order_id,
        "error": "Order not found"
    }


# Function declaration
lookup_tool = types.FunctionDeclaration(
    name="lookup_order_status",
    description="Look up the status and expected delivery date of a customer order.",
    parameters={
        "type": "OBJECT",
        "properties": {
            "order_id": {
                "type": "STRING",
                "description": "The customer's order ID"
            }
        },
        "required": ["order_id"]
    }
)

# Configure tool
tool = types.Tool(
    function_declarations=[lookup_tool]
)

config = types.GenerateContentConfig(
    tools=[tool]
)


# Main application
print("=" * 45)
print("       TICKETPILOT AI ASSISTANT")
print("=" * 45)

question = input("\nAsk about your order: ")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=question,
    config=config
)

# Handle function call
if response.function_calls:

    for function_call in response.function_calls:

        print("\nAI is checking your order...")

        if function_call.name == "lookup_order_status":

            result = lookup_order_status(
                function_call.args["order_id"]
            )

            # Send result back to Gemini
            final_response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=[
                    types.Content(
                        role="user",
                        parts=[types.Part(text=question)]
                    ),
                    response.candidates[0].content,
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_function_response(
                                name="lookup_order_status",
                                response=result
                            )
                        ]
                    )
                ],
                config=types.GenerateContentConfig(
                    tools=[tool]
                )
            )

            print("\nTicketPilot:", final_response.text)

else:
    print("\nTicketPilot:", response.text)