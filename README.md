# TicketPilot - Tool-Calling LLM Agent

## Overview

TicketPilot is a Python-based AI customer support assistant powered by Google's Gemini API.

The project demonstrates how a Large Language Model (LLM) can identify when it needs external information, request a Python function to retrieve that information, and use the result to generate an accurate response.

For this project, TicketPilot helps customers check their order status using their order IDs.

## How It Works

TicketPilot uses LLM tool calling to connect Gemini with Python functions.

The workflow:

1. A customer asks about an order.
2. Gemini determines whether it needs additional information.
3. Gemini requests the `lookup_order_status` function.
4. Python executes the function and searches the sample order database.
5. The function returns the order details to Gemini.
6. Gemini generates a natural-language response using the returned information.

The model does not independently invent order details. It relies on the result returned by the Python function.

## Features

- Interactive customer support conversation.
- Order lookup using unique order IDs.
- Gemini function calling.
- Python function execution.
- Handles existing and unknown order IDs.
- Conversation history for follow-up questions.
- Secure API key management using environment variables.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK (`google-genai`)
- Python dotenv (`python-dotenv`)

## Project Structure
ticketpilot/
|-- main.py
|-- tools.py
|-- .env
|-- .gitignore
|-- requirements.txt
|-- README.md
**Note:** The `.env` file is excluded from GitHub because it contains private API credentials.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ekisahgodknows-ship-it/ticketpilot-tool-calling-agent.git
cd ticketpilot-tool-calling-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows Command Prompt:

```bash
venv\Scripts\activate.bat
```

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

### 6. Run the application

```bash
python main.py
```

## Example Interaction

Customer:

```text
Where is my order?
```

TicketPilot:

```text
Could you please provide your order ID?
```

Customer:

```text
ORD1002
```

TicketPilot:

```text
Your order ORD1002 for a Samsung Galaxy S25
is currently In Transit. It is expected to be
delivered by November 30, 2026.
```

Unknown order IDs are handled with a not-found response rather than invented order information.

## Sample Data

The project uses five fictional hardcoded orders for demonstration and testing.

It is not connected to a real order management system.

## Key Learning Outcomes

Through this project, I explored:

- Connecting Python applications to an LLM API.
- Defining tools using JSON function schemas.
- Understanding model-generated function calls.
- Extracting function names and arguments from API responses.
- Executing Python functions based on model requests.
- Returning function results to an LLM.
- Building a conversational tool-calling workflow.

## Security

API credentials are stored in a local `.env` file and excluded from version control using `.gitignore`.

Never commit or publish your actual API key.

## Project Information

**Project:** Your First Tool-Calling LLM Call  
**Program:** SkillMe AI Engineer Virtual Internship  
**Developer:** Ekisah Godknows Shedrach  
**Status:** Week 1 Project