import sqlite3
import re
from ..config import DB_PATH
from .llm import LLMClient

SQL_SYSTEM_PROMPT = """You are a SQL query generator for MediAssist Health Network.
Given a natural language question, generate a valid SQLite query.

Database schema:
- claims table: id, claim_id, patient_name, department, insurance_provider, claim_amount, status (pending/approved/escalated/denied), claim_date, service_date
- maintenance_tickets table: id, ticket_id, equipment_name, equipment_category, issue_type, priority (low/medium/high/critical), status (open/in_progress/resolved/closed), reported_date, resolved_date

Rules:
- Return ONLY the SQL query, no explanations
- Use proper SQLite syntax
- Do not wrap in markdown code fences
- Do not add any text before or after the SQL"""


def sql_rag_chain(question: str) -> str:
    llm = LLMClient()

    sql_prompt = f"Generate a SQL query for this question: {question}"
    raw_sql = llm.generate(sql_prompt, SQL_SYSTEM_PROMPT)

    sql_query = extract_sql(raw_sql)

    result = execute_sql(sql_query)

    answer_prompt = f"""Based on the following database query result, provide a natural language answer.

Question: {question}

SQL Query executed: {sql_query}

Query Result:
{result}

Provide a clear, concise answer in natural language. Include specific numbers and details from the result."""

    answer = llm.generate(answer_prompt, "You are a healthcare data analyst. Provide clear, accurate answers based on database results.")

    return answer


def extract_sql(raw_output: str) -> str:
    cleaned = raw_output.strip()

    patterns = [
        r"```sql\s*(.*?)\s*```",
        r"```\s*(.*?)\s*```",
        r"(SELECT\s+.*?)(?:;|$)",
    ]

    for pattern in patterns:
        match = re.search(pattern, cleaned, re.DOTALL | re.IGNORECASE)
        if match:
            sql = match.group(1).strip()
            if sql.upper().startswith("SELECT"):
                return sql

    if cleaned.upper().startswith("SELECT"):
        return cleaned.rstrip(";")

    raise ValueError(f"Could not extract valid SQL from: {raw_output}")


def execute_sql(sql_query: str) -> str:
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()

    try:
        cursor.execute(sql_query)
        columns = [description[0] for description in cursor.description] if cursor.description else []
        rows = cursor.fetchall()

        if not rows:
            return "No results found."

        result_lines = [", ".join(columns)]
        for row in rows[:20]:
            result_lines.append(", ".join(str(v) for v in row))

        return "\n".join(result_lines)

    except Exception as e:
        return f"SQL execution error: {str(e)}"
    finally:
        conn.close()
