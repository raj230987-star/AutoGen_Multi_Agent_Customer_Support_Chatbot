
# 🤖 AutoGen Multi-Agent Customer Support Chatbot

## 📌 Project Overview

An intelligent AI-powered Multi-Agent Customer Support Chatbot developed using Microsoft AutoGen, OpenAI and Streamlit.

The system uses a central Manager Agent to analyze user queries and dynamically delegate them to one of four specialized department agents: IT, Admin, Accounts and Purchase.

Each department agent analyzes the assigned question and provides a relevant, professional response.

## 🎯 Project Objectives

- Implement a multi-agent AI architecture.
- Automate customer support query classification.
- Enable intelligent department-wise agent routing.
- Provide specialized responses to user queries.
- Develop an interactive Streamlit chatbot interface.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Question] --> B[Manager Agent]
    B --> C[IT Agent]
    B --> D[Admin Agent]
    B --> E[Accounts Agent]
    B --> F[Purchase Agent]
    C --> G[Response to User]
    D --> G
    E --> G
    F --> G
    B -->|Unrelated Query| H[General Support]
    H --> G
```

## 🤖 Agent Responsibilities

| Agent | Responsibilities |
|---|---|
| Manager Agent | Query analysis, classification and delegation |
| IT Agent | Hardware, software, network and technical support |
| Admin Agent | Leave, attendance and office administration |
| Accounts Agent | Salary, invoices, payments and reimbursement |
| Purchase Agent | Procurement, quotations, vendors and purchase orders |

## ✨ Key Features

- Five specialized AI agents
- Intelligent query classification
- Dynamic department routing
- Department-specific responses
- Interactive Streamlit chatbot
- Session-based chat history
- Agent identification
- Response time measurement
- General query handling
- Clear conversation functionality
- Environment-based API key configuration

## 🛠️ Technologies Used

- Python
- Microsoft AutoGen
- OpenAI GPT-4o-mini
- Streamlit
- Python-dotenv
- Asyncio
- VS Code
- Git and GitHub

## 📂 Project Structure

```text
AutoGen_Multi Agent_Customer_Support_Chatbot/
├── app.py
├── support_agents.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
    ├── Chatbot_Home.png
    ├── IT_Agent_Output.png
    ├── Admin_Agent_Output.png
    ├── Accounts_Agent_Output.png
    ├── Purchase_Agent_Output.png
    └── General_Support_Output.png
```

## ⚙️ Installation and Setup

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project directory.

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o-mini
```

Never upload your actual API key to GitHub.

### 5. Run the terminal application

```bash
python support_agents.py
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

## 🔄 Workflow

1. The user submits a support question.
2. The Manager Agent analyzes the question.
3. The Manager Agent identifies the relevant department.
4. The application forwards the question to the selected agent.
5. The department agent generates a specialized response.
6. The chatbot displays the response, department name and response time.

## 🧪 Sample Test Queries

| User Query | Assigned Agent |
|---|---|
| My laptop is not connecting to Wi-Fi. | IT Agent |
| How can I apply for casual leave? | Admin Agent |
| How can I claim travel reimbursement? | Accounts Agent |
| How can I raise a purchase order? | Purchase Agent |
| Tell me a joke. | Manager Agent |

## 📸 Application Screenshots

### Chatbot Home Page

![Home Page](screenshots/Chatbot_Home.png)

### IT Department Agent

![IT Agent](screenshots/IT_Agent_Output.png)

### Admin Department Agent

![Admin Agent](screenshots/Admin_Agent_Output.png)

### Accounts Department Agent

![Accounts Agent](screenshots/Accounts_Agent_Output.png)

### Purchase Department Agent

![Purchase Agent](screenshots/Purchase_Agent_Output.png)

### General Support

![General Support](screenshots/General_Support_Output.png)

## ⚠️ Current Limitations

- The agents provide general guidance rather than verified company records.
- Chat history is displayed in the interface, but agents process each query independently.
- Department availability indicators are static.
- An active internet connection and valid OpenAI API key are required.

## 🚀 Future Enhancements

- Conversational memory
- Company knowledge base integration using RAG
- Employee authentication
- Automated support ticket generation
- Database integration
- Human escalation mechanism
- Email and Slack integration
- Support analytics dashboard

## 📚 Learning Outcomes

- Multi-agent AI application development
- Manager-based agent orchestration
- Dynamic task delegation
- AutoGen framework implementation
- OpenAI API integration
- Asynchronous Python programming
- Streamlit chatbot development

## 👨‍💻 Developer

**Rajesh B**

Generative AI Learning Project

GitHub: https://github.com/raj230987-star

## 🏁 Conclusion

This project demonstrates how multiple specialized AI agents can collaborate through a central Manager Agent to automate customer support and deliver department-specific responses efficiently.
