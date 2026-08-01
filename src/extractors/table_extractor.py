"""
Table Structured Output Extractor.
Organizes text into structured rows and columns (Table).
"""

import re
from typing import List, Dict, Any, Optional
from src.models_loader import ModelRunner

try:
    from tabulate import tabulate
    HAS_TABULATE = True
except ImportError:
    HAS_TABULATE = False

def extract_table(
    text: str,
    columns: Optional[List[str]] = None,
    runner: Optional[ModelRunner] = None
) -> str:
    """
    Convert unstructured input into a structured table string.

    Args:
        text (str): Input text describing items/prices/data.
        columns (List[str], optional): List of target column header names.
        runner (ModelRunner, optional): Custom ModelRunner instance.

    Returns:
        str: Formatted tabular text.
    """
    if runner is None:
        runner = ModelRunner()

    cols_str = " | ".join(columns) if columns else "Product | Price"

    prompt = f"""
Convert the following text into a table with columns: {cols_str}

Text:
{text}
"""
    raw_output = runner.generate(prompt)

    # Standardize output as tabular text using tabulate if raw_output needs formatting
    rows = []
    # Match patterns like "Product A price 20" or "Product: A | Price: 20"
    matches = re.findall(r"(?:Product\s+)?([A-Za-z0-9\s]+?)\s+(?:price|Price|\:|\-)?\s*\$?(\d+(?:\.\d+)?)", text)
    if matches:
        for item, price in matches:
            rows.append([item.strip(), price.strip()])

    if rows:
        headers = columns if columns else ["Product", "Price"]
        if HAS_TABULATE:
            return tabulate(rows, headers=headers, tablefmt="simple")
        else:
            # Fallback simple ascii table formatter
            header_line = f"{headers[0]:<12} {headers[1]:<8}"
            sep_line = "-" * 12 + " " + "-" * 8
            row_lines = [f"{r[0]:<12} {r[1]:<8}" for r in rows]
            return "\n".join([header_line, sep_line] + row_lines)

    return raw_output
