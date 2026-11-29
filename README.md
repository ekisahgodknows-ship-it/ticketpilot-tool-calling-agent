# TicketPilot – Tool-Calling LLM Agent

## Overview

TicketPilot is a simple AI-powered customer support assistant built with Python and Google's Gemini API.

It demonstrates how a Large Language Model (LLM) can identify when it needs external information, request a Python function to retrieve that information, and use the result to provide an accurate response.

For this project, TicketPilot helps customers check the status of their orders using their order IDs.

## How It Works

TicketPilot uses **LLM tool calling** to connect Gemini with a Python function.

The process works as follows:

1. A customer asks about an order.
2. Gemini determines whether it needs to retrieve order information.
3. If necessary, Gemini requests the `lookup_order_status` function.
4. Python executes the function and searches the sample order database.
5. The function returns the order details to Gemini.
6. Gemini uses the returned information to generate a natural-language response.

The AI does not independently invent order details. It relies on the information returned by the Python function.

## Features

- Interactive customer support conversation.
- Order lookup using unique order IDs.
- Gemini function calling.
- Python function execution.
- Handles existing and unknown order IDs.
- Uses conversation history to support follow-up questions.
- Keeps API credentials in an environment file.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK (`google-genai`)
- Python dotenv (`python-dotenv`)

## Project Structure

```text
ticketpilot/
│
├── main.py
├── tools.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

**Note:** The `.env` file contains the API key and must not be uploaded to GitHub.

## Getting Started

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ticketpilot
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

Create a `.env` file in the project root and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

### 6. Run the application

```bash
python main.py
```

## Example

A customer can enter:

```text
Where is my order?
```

TicketPilot asks for the order ID.

The customer then enters:

```text
ORD1002
```

The Python function retrieves the order information, and TicketPilot responds with the result.

Example response:

```text
Your order ORD1002 for a Samsung Galaxy S25 is currently
In Transit. It is expected to be delivered by November 30, 2026.
```

An unknown order ID is handled by returning a not-found result rather than inventing order details.

## Sample Data

The project uses five hardcoded sample orders for demonstration and testing.

These are fictional records and are not connected to a real order management system.

## What I Learned

Through this project, I explored:

- Connecting Python applications to an LLM API.
- Defining tools using a JSON function schema.
- Understanding model-generated function calls.
- Extracting function names and arguments from an API response.
- Executing Python functions based on model requests.
- Returning function results to an LLM.
- Building a basic conversational tool-calling workflow.

## Security

API credentials are stored in a local `.env` file and excluded from version control through `.gitignore`.

Never publish your actual API key.

## Project Status

Completed as the Week 1 practical project for the SkillMe AI Engineer Virtual Internship.

**Project:** Your First Tool-Calling LLM Call  
**Developer:** Ekisah Godknows Shedrach