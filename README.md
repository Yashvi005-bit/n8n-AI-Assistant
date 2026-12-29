# 🤝 AI-Powered Personal Assistant | n8n + Google Gemini + Python

An intelligent, AI-powered Personal Assistant built using **n8n, Google Gemini, Python, and Streamlit**. It automates everyday tasks through natural language conversations, allowing users to manage emails, calendar events, tasks, notes, and expenses from a single chat interface.

The project combines AI agents, workflow automation, API integrations, and conversational memory to create a practical personal productivity assistant.

---

## 🚀 Project Overview

The AI Personal Assistant acts as a centralized productivity system that understands natural language instructions and performs tasks using connected applications and automation workflows.

Instead of manually switching between multiple applications, users can interact with the assistant through a simple chat interface.

**Example:**
- "Check my calendar for tomorrow."
- "Send an email to Rahul."
- "Create a task to complete the project by Friday."
- "Save a note about today's meeting."
- "Add ₹500 to my expenses."

The AI Agent interprets the request, selects the appropriate tool, executes the workflow, and returns the result to the user.

---

## ✨ Key Features

### 1. AI-Powered Conversational Assistant
- Integrated Google Gemini as the underlying LLM.
- Understands natural language instructions.
- Uses an AI Agent to decide which tools to execute.
- Maintains conversation context using Simple Memory.
- Supports continuous conversations through a Streamlit chat interface.

### 2. Gmail Automation
- Retrieve individual email messages.
- Fetch multiple emails.
- Send emails directly through natural language instructions.

### 3. Google Calendar Management
- Create calendar events.
- Retrieve individual events.
- Fetch multiple calendar events.
- Simplify meeting and schedule management.

### 4. Google Tasks Management
- Create new tasks.
- Retrieve individual tasks.
- Fetch multiple tasks.
- Delete existing tasks.

### 5. Google Docs Integration
- Create new Google Docs.
- Add notes to existing documents.
- Retrieve saved notes and document content.

### 6. Expense Tracking
- Add expenses to Google Sheets.
- Retrieve previously recorded expenses.
- Perform calculations using an integrated Calculator tool.

### 7. Web Search
- Integrated Google Search through SerpAPI.
- Retrieve relevant information from the web.
- Extend the assistant's capabilities beyond predefined automation tools.

---

## 🏗️ System Architecture

The project uses a modular architecture where Streamlit handles user interaction and n8n manages AI orchestration and external application integrations.

```text
              USER
                |
                v
       STREAMLIT CHAT UI
          (Python)
                |
                v
          HTTP POST
                |
                v
          N8N WEBHOOK
                |
                v
           AI AGENT
                |
       +--------+---------+
       |        |         |
       v        v         v
     GEMINI   MEMORY    AI TOOLS
                         |
        +----------------+----------------+
        |        |       |       |         |
        v        v       v       v         v
      Gmail  Calendar  Tasks  Google    Search
                              Docs/Sheets
        |
        v
   RESPOND TO WEBHOOK
        |
        v
   STREAMLIT CHAT UI
        |
        v
     AI RESPONSE
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend and application logic |
| Streamlit | Interactive chat interface |
| n8n | Workflow automation and orchestration |
| Google Gemini | Large Language Model |
| AI Agent | Intelligent tool selection and execution |
| Simple Memory | Conversational context |
| Webhooks | Communication between Python and n8n |
| Gmail API / Integration | Email automation |
| Google Calendar | Event management |
| Google Tasks | Task management |
| Google Docs | Note creation and retrieval |
| Google Sheets | Expense tracking |
| SerpAPI | Web search |

---

## 🔄 Workflow Explanation

The workflow follows these steps:

1. The user enters a natural language query through the Streamlit chat interface.
2. Python sends the message and conversation session ID to the n8n Production Webhook.
3. The AI Agent receives the user's request.
4. Google Gemini processes the request and determines the appropriate action.
5. The AI Agent accesses the relevant connected tool.
6. Simple Memory maintains the conversation context across messages.
7. The selected tool executes the requested operation.
8. The result is returned through the Respond to Webhook node.
9. Streamlit displays the assistant's response.


---

## ⚙️ Installation & Setup

### Prerequisites

Make sure you have:

- Python 3.10 or above.
- n8n installed and running.
- Google Gemini API credentials.
- Google account with the required integrations enabled.
- SerpAPI key (for web search).

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Personal-Assistant.git

cd AI-Personal-Assistant
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure n8n

1. Start your n8n instance.
2. Import the workflow JSON file.
3. Configure Google Gemini credentials.
4. Configure Gmail, Google Calendar, Google Tasks, Google Docs and Google Sheets credentials.
5. Configure SerpAPI credentials.
6. Verify the AI Agent, Memory and tool connections.
7. Publish or activate the workflow.
8. Copy the Production Webhook URL.

### Step 5: Configure the Webhook

Update the webhook URL in `app.py`:

```python
WEBHOOK_URL = "YOUR_N8N_PRODUCTION_WEBHOOK_URL"
```

Ensure the Python application sends the message and a consistent session ID:

```python
payload = {
    "chatInput": user_message,
    "sessionId": session_id
}
```

The n8n workflow should use these fields to process the request and maintain conversation continuity.

### Step 6: Run the Application

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal and start chatting with your Personal Assistant!

---

## 🎯 Skills Demonstrated

This project demonstrates practical implementation of:

- AI Agent Development
- LLM Integration (Google Gemini)
- n8n Workflow Automation
- Prompt-Based Tool Selection
- Conversational Memory Management
- REST API Integration
- Webhook Communication
- Python Backend Development
- Streamlit Application Development
- Google Workspace Automation
- Multi-Tool AI Orchestration
- Error Handling and Debugging

---

## 📸 Application Preview

### Personal Assistant Interface
<img width="1897" height="910" alt="image" src="https://github.com/user-attachments/assets/e12b72ed-3292-4f7b-bfdb-aa779b7cad76" />


### n8n Automation Workflow
<img width="1462" height="841" alt="image" src="https://github.com/user-attachments/assets/f9fe8a3f-9575-4b73-8693-9702990fb7df" />





**Built with Python, n8n, Google Gemini, and a passion for automation.**
