
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import lookup_order_status

# 1. Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# 2. Connect to Gemini
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(api_version="v1beta")
)

# 3. Describe the available tool
tool_schema = {
    "function_declarations": [
        {
            "name": "lookup_order_status",
            "description": "Finds a customer's order details using their order ID.",
            "parameters": {
                "type": "OBJECT",
                "properties": {
                    "order_id": {
                        "type": "STRING",
                        "description": "The unique ID of the customer's order."
                    }
                },
                "required": ["order_id"]
            }
        }
    ]
}

# 4. Give Gemini its instructions
system_instruction = """
You are TicketPilot, a friendly customer support assistant.

Your responsibilities:
1. Help customers check their order details.
2. If a customer asks about an order without providing an order ID,
   politely ask for it.
3. If the customer provides the order ID in a later message,
   use the lookup_order_status tool.
4. Remember order IDs and order details from earlier messages.
5. Use previously retrieved order details to answer follow-up questions.
6. Never invent order details. Only use information returned
   by the lookup_order_status tool.
7. Keep your responses friendly and concise.
"""

# 5. Configure Gemini
generation_config = {
    "tools": [tool_schema],
    "system_instruction": system_instruction
}

# 6. Store conversation messages
conversation_history = []

print("\nWelcome to TicketPilot!")
print("Ask me about your order. Type 'exit' to quit.")

# 7. Keep the conversation running
while True:

    user_message = input("\nYou: ").strip()

    if user_message.lower() == "exit":
        print("TicketPilot: Goodbye!")
        break

    if not user_message:
        continue

    # Add customer's message to conversation history
    conversation_history.append(
        types.Content(
            role="user",
            parts=[types.Part(text=user_message)]
        )
    )

    # 8. Send conversation to Gemini
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=conversation_history,
        config=generation_config
    )
    print("\nRaw Gemini API response:")
    print(response)
    # 9. Check whether Gemini requested a tool
    function_call = None

    for part in response.candidates[0].content.parts:
        if part.function_call:
            function_call = part.function_call
            break

    if function_call:

        print("\nGemini requested:", function_call.name)

        if function_call.name == "lookup_order_status":

            # 10. Execute the Python function
            order_id = function_call.args["order_id"]

            tool_result = lookup_order_status(order_id)

            print("Tool result:", tool_result)

            # Store Gemini's tool request
            conversation_history.append(
                response.candidates[0].content
            )

            # 11. Send tool result back to Gemini
            conversation_history.append(
                types.Content(
                    role="user",
                    parts=[
                        types.Part.from_function_response(
                            name=function_call.name,
                            response=tool_result
                        )
                    ]
                )
            )

            follow_up = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=conversation_history,
                config=generation_config
            )

            # Store Gemini's final response
            conversation_history.append(
                follow_up.candidates[0].content
            )

            print("\nTicketPilot:", follow_up.text)

    else:

        # Gemini responded without using a tool
        conversation_history.append(
            response.candidates[0].content
        )

        print("\nTicketPilot:", response.text)
