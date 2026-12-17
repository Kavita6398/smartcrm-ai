# SmartCRM AI 🤖

### AI-Powered Zoho CRM Assistant using LangGraph, Groq, MCP & FastAPI

SmartCRM AI is an AI-powered CRM assistant that enables users to interact with Zoho CRM using natural language.

Instead of manually navigating CRM modules and writing queries, users can ask questions in plain English. The AI agent converts user requests into Zoho CRM COQL queries, retrieves relevant CRM records through the Model Context Protocol (MCP), and generates human-readable responses using a Large Language Model (LLM).

The project explores practical applications of **Agentic AI, LLM integration, MCP, workflow orchestration, and backend API development**.

---

## 🚀 Key Features

- **Natural Language Interaction:** Ask questions about CRM data using everyday language.
- **AI-Powered Query Generation:** Convert natural-language questions into Zoho CRM COQL queries.
- **MCP Integration:** Connect with Zoho CRM through the Model Context Protocol.
- **LangGraph Workflow:** Execute a structured multi-step AI agent workflow.
- **LLM-Powered Responses:** Use Groq-hosted GPT-OSS 120B to interpret questions and summarize CRM results.
- **FastAPI Backend:** Expose AI functionality through REST APIs.
- **Read-Only CRM Access:** Retrieve CRM records without performing write operations.
- **Swagger API Documentation:** Test endpoints through FastAPI's interactive documentation.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["User"] --> B["FastAPI Backend"]
    B --> C["Chat API"]
    C --> D["LangGraph CRM Agent"]

    D --> E["Generate COQL Query"]
    E --> F["Validate Query"]

    F --> G["Zoho CRM MCP"]
    G --> H["Zoho CRM"]

    H --> I["CRM Records"]
    I --> J["Groq LLM"]
    J --> K["AI-Generated Response"]
    K --> B
    B --> A
```

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API framework |
| LangGraph | AI agent workflow orchestration |
| LangChain | LLM and MCP integration |
| Groq | LLM inference provider |
| GPT-OSS 120B | Language model |
| Model Context Protocol (MCP) | CRM tool integration |
| FastMCP | MCP client |
| Zoho CRM | CRM data source |
| COQL | Zoho CRM query language |
| Pydantic | Request and response validation |
| Git & GitHub | Version control |

## 🔄 AI Agent Workflow

SmartCRM AI currently uses a three-node LangGraph workflow.

### 1. Generate COQL Query

The LLM understands the user's question and generates a Zoho CRM COQL SELECT query.

Example user request:

```text
Show me the first five leads from my Zoho CRM.
```

Generated query:

```sql
SELECT id, Last_Name, First_Name, Company
FROM Leads
WHERE id is not null
LIMIT 0, 5
```

### 2. Execute CRM Query

The generated query is validated and executed through the Zoho CRM MCP tool:

```text
ZohoCRM_executeCOQLQuery
```

The MCP server communicates with Zoho CRM and returns the requested records.

### 3. Summarize CRM Results

The retrieved CRM data is passed to the Groq LLM, which converts the structured response into a readable answer.

The final answer is returned through the FastAPI endpoint.

## 📁 Project Structure

```text
smartcrm-ai/
│
├── .env
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
│
└── backend/
    └── app/
        │
        ├── __init__.py
        ├── main.py
        │
        ├── agents/
        │   ├── __init__.py
        │   └── crm_agent.py
        │
        ├── api/
        │   ├── __init__.py
        │   └── chat_routes.py
        │
        ├── config/
        │   ├── __init__.py
        │   └── settings.py
        │
        ├── database/
        │   └── __init__.py
        │
        ├── services/
        │   ├── __init__.py
        │   ├── llm_service.py
        │   └── mcp_client.py
        │
        ├── test_mcp_connection.py
        ├── test_get_modules.py
        ├── test_coql_query.py
        ├── test_llm.py
        └── test_crm_agent.py
```

### Important Files

| File | Responsibility |
|---|---|
| `main.py` | Initializes the FastAPI application |
| `agents/crm_agent.py` | Implements the LangGraph CRM agent |
| `api/chat_routes.py` | Defines the chat REST endpoint |
| `config/settings.py` | Loads environment configuration |
| `services/llm_service.py` | Configures the Groq LLM |
| `services/mcp_client.py` | Connects to Zoho CRM MCP and discovers tools |
| `test_crm_agent.py` | Tests the complete AI agent workflow |

## 💻 Installation & Setup

### Prerequisites

- Python 3.11 or later (a compatible Python environment is required)
- Git
- Zoho CRM account
- Groq API key
- Access to a configured Zoho CRM MCP endpoint

### 1. Clone the Repository

```bash
git clone https://github.com/Kavita6398/smartcrm-ai.git
```

```bash
cd smartcrm-ai
```

### 2. Create a Virtual Environment

Windows PowerShell:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
ZOHO_MCP_URL=your_zoho_mcp_endpoint
APP_ENV=development
```

Replace the placeholder values with your own credentials and configured MCP endpoint.

**Security:** Never commit your `.env` file or expose API keys and OAuth credentials publicly.

### 5. Run the Application

Navigate to the backend directory:

```powershell
cd backend
```

Start the FastAPI server:

```powershell
uvicorn app.main:app --reload
```

### 6. Open Swagger Documentation

Visit:

```text
http://127.0.0.1:8000/docs
```

## 🔌 API Usage

### Chat Endpoint

**POST** `/chat/`

Request:

```json
{
  "message": "Show me the first five leads from my Zoho CRM."
}
```

Example response:

```json
{
  "answer": "Here are the first five leads in your Zoho CRM..."
}
```

### Health Check

**GET** `/health`

Example response:

```json
{
  "status": "healthy"
}
```

## 🧪 Testing

The project includes individual test scripts for its main integrations.

Run these commands from the `backend` directory:

```powershell
python -m app.test_llm
```

```powershell
python -m app.test_mcp_connection
```

```powershell
python -m app.test_get_modules
```

```powershell
python -m app.test_coql_query
```

```powershell
python -m app.test_crm_agent
```

## 🛣️ Development Roadmap

- [x] Python backend project setup
- [x] Groq LLM integration
- [x] Zoho CRM MCP integration
- [x] CRM module discovery
- [x] COQL query execution
- [x] LangGraph agent workflow
- [x] FastAPI integration
- [x] Swagger API testing
- [x] GitHub repository setup
- [ ] Interactive AI chat frontend
- [ ] Dynamic CRM module and field selection
- [ ] Advanced natural-language CRM queries
- [ ] Conversation memory and chat history
- [ ] Agent evaluation and observability
- [ ] Enhanced query security and access controls
- [ ] Docker containerization
- [ ] Kubernetes deployment
- [ ] AWS deployment and monitoring

## 🔐 Security Considerations

- API credentials are stored in environment variables.
- `.env` is excluded from version control.
- The current agent is designed for read-only CRM queries.
- Query validation restricts basic write and destructive SQL-like operations.
- Production deployment will require stronger query parsing, field/module allowlists, authentication, authorization, and audit logging.

## 🎯 Project Objective

The goal of SmartCRM AI is to explore how Agentic AI can simplify CRM operations through natural-language interfaces, structured tool execution, and intelligent data retrieval.

This project is also a practical learning journey covering:

- Agentic AI development
- LangGraph and LangChain
- Large Language Models
- Model Context Protocol
- Natural-language-to-query generation
- Backend API development
- AI application deployment

## 👩‍💻 Author

**Kavita Gupta**

Software Developer | AI/ML & GenAI Enthusiast

GitHub: [Kavita6398](https://github.com/Kavita6398)

Project Repository: [SmartCRM AI](https://github.com/Kavita6398/smartcrm-ai)

---

⭐ If you find this project interesting, feel free to explore the repository and follow its development.
