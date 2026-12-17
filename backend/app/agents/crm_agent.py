
import json
import re
from typing import TypedDict

from fastmcp import Client
from langchain.mcp import MCPAdapter
from langgraph.graph import StateGraph, START, END

from app.config.settings import settings
from app.services.llm_service import get_llm


# --------------------------------------------------
# 1. LANGGRAPH STATE
# --------------------------------------------------

class CRMState(TypedDict):
    question: str
    coql: str
    crm_data: str
    answer: str


# --------------------------------------------------
# 2. EXTRACT MCP RESULT
# --------------------------------------------------

def extract_result(result):
    """
    Convert MCP tool output into a readable JSON string.
    """

    if isinstance(result, list):
        for item in result:
            if isinstance(item, dict) and "text" in item:
                try:
                    parsed = json.loads(item["text"])
                    return json.dumps(parsed, ensure_ascii=False)
                except (ValueError, TypeError):
                    return item["text"]

    if isinstance(result, dict):
        return json.dumps(result, ensure_ascii=False)

    return str(result)


# --------------------------------------------------
# 3. VALIDATE COQL QUERY
# --------------------------------------------------

def validate_coql(query: str) -> str:
    """
    Basic read-only COQL validation.
    """

    query = query.strip()

    # Query must start with SELECT
    if not re.match(r"(?is)^\s*SELECT\b", query):
        raise ValueError("Only SELECT queries are allowed.")

    # Block multiple statements
    if ";" in query:
        raise ValueError("Multiple SQL statements are not allowed.")

    # Block write or destructive operations
    forbidden_pattern = (
        r"\b(INSERT|UPDATE|DELETE|UPSERT|DROP|TRUNCATE|ALTER)\b"
    )

    if re.search(forbidden_pattern, query, flags=re.IGNORECASE):
        raise ValueError("Only read-only queries are allowed.")

    # Require WHERE clause
    if not re.search(r"\bWHERE\b", query, flags=re.IGNORECASE):
        raise ValueError("COQL query must contain a WHERE clause.")

    return query


# --------------------------------------------------
# 4. NORMALIZE GENERATED COQL
# --------------------------------------------------

def normalize_coql(query: str) -> str:
    """
    Clean LLM output and ensure WHERE appears before LIMIT.
    """

    query = query.strip()

    # Remove Markdown SQL code fences
    query = re.sub(
        r"^```(?:sql)?\s*|\s*```$",
        "",
        query,
        flags=re.IGNORECASE
    ).strip()

    # Locate WHERE and LIMIT
    where_match = re.search(
        r"\bWHERE\b",
        query,
        flags=re.IGNORECASE
    )

    limit_match = re.search(
        r"\bLIMIT\b",
        query,
        flags=re.IGNORECASE
    )

    # If WHERE is missing, insert it before LIMIT
    if where_match is None:

        if limit_match:
            query = (
                query[:limit_match.start()].rstrip()
                + "\nWHERE id is not null\n"
                + query[limit_match.start():].strip()
            )
        else:
            query += "\nWHERE id is not null"

    # If WHERE appears after LIMIT, move it before LIMIT
    else:
        if limit_match and where_match.start() > limit_match.start():

            limit_part = query[
                limit_match.start():where_match.start()
            ].strip()

            where_condition = query[
                where_match.end():
            ].strip()

            query = (
                query[:limit_match.start()].rstrip()
                + "\nWHERE "
                + where_condition
                + "\n"
                + limit_part
            )

    return validate_coql(query)


# --------------------------------------------------
# 5. MAIN CRM AGENT
# --------------------------------------------------

async def run_crm_agent(user_message: str):

    if not settings.ZOHO_MCP_URL:
        raise ValueError("ZOHO_MCP_URL is missing from .env")

    if not user_message or not user_message.strip():
        raise ValueError("User message cannot be empty.")

    llm = get_llm()

    # Connect to Zoho CRM MCP
    client = Client(
        settings.ZOHO_MCP_URL,
        auth="oauth"
    )

    async with MCPAdapter(client) as adapter:

        # Discover available MCP tools
        tools = await adapter.list_tools()

        coql_tool = next(
            (
                tool for tool in tools
                if tool.name == "ZohoCRM_executeCOQLQuery"
            ),
            None
        )

        if coql_tool is None:
            raise RuntimeError("Zoho CRM COQL tool not found.")

        # ------------------------------------------
        # NODE 1: GENERATE COQL QUERY
        # ------------------------------------------

        async def generate_query(state: CRMState):

            prompt = f"""
You are a Zoho CRM COQL query generator.

Generate one valid, read-only Zoho CRM COQL SELECT query.

User request:
{state['question']}

Rules:
- Use Leads as the module for lead-related questions.
- Use these fields: id, Last_Name, First_Name, Company.
- Always include WHERE id is not null.
- For five records, use LIMIT 0, 5.
- WHERE must appear before LIMIT.
- Return only the COQL query.
- Do not return Markdown or explanations.

Example:
SELECT id, Last_Name, First_Name, Company
FROM Leads
WHERE id is not null
LIMIT 0, 5
"""

            response = await llm.ainvoke(prompt)

            raw_query = str(response.content)

            query = normalize_coql(raw_query)

            print("\n========== GENERATED COQL ==========")
            print(query)

            return {
                "coql": query
            }

        # ------------------------------------------
        # NODE 2: EXECUTE ZOHO CRM QUERY
        # ------------------------------------------

        async def execute_query(state: CRMState):

            print("\n========== EXECUTING ZOHO CRM QUERY ==========")

            result = await coql_tool.ainvoke(
                {
                    "body": {
                        "select_query": state["coql"]
                    }
                }
            )

            crm_data = extract_result(result)

            print("\n========== CRM DATA RECEIVED ==========")
            print(crm_data)

            return {
                "crm_data": crm_data
            }

        # ------------------------------------------
        # NODE 3: SUMMARIZE CRM RESULTS
        # ------------------------------------------

        async def summarize_results(state: CRMState):

            prompt = f"""
You are SmartCRM AI, a Zoho CRM assistant.

Answer the user's question using only the supplied CRM data.

Rules:
- Never invent CRM records.
- Never assume missing values.
- If the CRM returns an error, explain it honestly.
- If no records are returned, clearly say that no matching records were found.
- Keep the response clear and concise.
- Do not expose unnecessary technical details.

User question:
{state['question']}

CRM data:
{state['crm_data']}
"""

            response = await llm.ainvoke(prompt)

            answer = str(response.content)

            print("\n========== CRM SUMMARY GENERATED ==========")

            return {
                "answer": answer
            }

        # ------------------------------------------
        # 6. BUILD LANGGRAPH WORKFLOW
        # ------------------------------------------

        workflow = StateGraph(CRMState)

        workflow.add_node(
            "generate_query",
            generate_query
        )

        workflow.add_node(
            "execute_query",
            execute_query
        )

        workflow.add_node(
            "summarize_results",
            summarize_results
        )

        workflow.add_edge(
            START,
            "generate_query"
        )

        workflow.add_edge(
            "generate_query",
            "execute_query"
        )

        workflow.add_edge(
            "execute_query",
            "summarize_results"
        )

        workflow.add_edge(
            "summarize_results",
            END
        )

        graph = workflow.compile()

        print("\n========== SMARTCRM AI LANGGRAPH STARTED ==========")

        # ------------------------------------------
        # 7. RUN AGENT
        # ------------------------------------------

        result = await graph.ainvoke(
            {
                "question": user_message,
                "coql": "",
                "crm_data": "",
                "answer": ""
            }
        )

        return result["answer"]
