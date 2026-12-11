# TicketPilot – AI-Powered Order Support Assistant

## Overview
TicketPilot is an AI-powered order support assistant built using Python and Google's Gemini API.

It demonstrates how Large Language Models (LLMs) can use function calling to retrieve real information from external Python functions instead of generating answers based only on their knowledge.

## Features
- AI-powered customer interaction using Gemini.
- Automatic function calling.
- Order status lookup using Python.
- Structured JSON tool schema.
- Handles existing and unknown order IDs.
- Secure API key management using environment variables.

## Technologies Used
- Python
- Google Gemini API
- Google Gen AI SDK
- Python-dotenv

## How It Works
1. The user enters an order-related question.
2. Gemini identifies whether the order lookup tool is required.
3. Gemini calls the Python function `lookup_order_status()`.
4. Python retrieves the order details from a sample order dictionary.
5. The function result is sent back to Gemini.
6. Gemini generates a natural-language response.

## Sample Order Database

| Order ID | Status | Expected Delivery |
|---|---|---|
| A123 | Shipped | 15 December 2026 |
| B456 | Processing | 18 December 2026 |
| C789 | Delivered | 10 December 2026 |

## Project Structure

```text
TicketPilot/
│
├── main.py
├── .env
├── .gitignore
├── README.md
└── .venv/
```

## Installation

1. Clone the repository.
2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate the environment on Windows:

```powershell
.venv\Scripts\Activate
```

4. Install dependencies:

```bash
python -m pip install google-genai python-dotenv
```

5. Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

6. Run the application:

```bash
python main.py
```

## Security
API keys are stored in environment variables and are not included in the GitHub repository.

## Learning Outcomes
- Understanding LLM function calling.
- Creating Python functions as AI tools.
- Defining JSON tool schemas.
- Handling tool-call responses.
- Integrating Gemini API with Python.

## Future Improvements
- Add customer information lookup.
- Connect to a real order database.
- Support multiple tools in one conversation.
- Develop a web-based user interface.

## Author
THUVASIKA S
AI Engineer Intern