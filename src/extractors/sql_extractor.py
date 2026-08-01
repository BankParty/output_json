"""
Text-to-SQL Extractor Module.
Converts natural language questions into SQL query statements.
"""

from typing import Optional, Dict
from src.models_loader import ModelRunner

def extract_sql(
    question: str,
    table_name: str = "invoices",
    columns: Optional[list] = None,
    runner: Optional[ModelRunner] = None
) -> str:
    """
    Convert a natural language question into a SQL query.

    Args:
        question (str): User question (e.g., "Show total sales for vendor Amazon").
        table_name (str): SQL table name.
        columns (list, optional): Available table column names.
        runner (ModelRunner, optional): Custom ModelRunner instance.

    Returns:
        str: Generated SQL query string.
    """
    if runner is None:
        runner = ModelRunner()

    cols_str = "\n".join(columns) if columns else "invoice_number\nvendor\namount\ndate"

    prompt = f"""
Convert the question into SQL.

Question:
{question}

Table: {table_name}
Columns:
{cols_str}
"""
    raw_output = runner.generate(prompt)

    # Extract clean SQL statement
    import re
    sql_match = re.search(r"(SELECT\s+.*?;)", raw_output, re.IGNORECASE | re.DOTALL)
    if sql_match:
        return sql_match.group(1).strip()

    sql_clean = raw_output.replace("```sql", "").replace("```", "").strip()
    if not sql_clean.endswith(";"):
        sql_clean += ";"
        
    return sql_clean
