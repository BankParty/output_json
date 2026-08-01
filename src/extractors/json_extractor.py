"""
JSON Extractor Module.
Extracts structured JSON data from unstructured text using LLM prompts.
"""

import json
import re
from typing import Dict, Any, List, Optional
from src.models_loader import ModelRunner

def extract_json(
    text: str,
    fields: Optional[List[str]] = None,
    runner: Optional[ModelRunner] = None
) -> Dict[str, Any]:
    """
    Extract structured data from unstructured text into a Python dictionary (JSON).

    Args:
        text (str): Unstructured raw text.
        fields (List[str], optional): List of expected field names.
        runner (ModelRunner, optional): Custom ModelRunner instance.

    Returns:
        Dict[str, Any]: Parsed JSON dictionary.
    """
    if runner is None:
        runner = ModelRunner()

    field_str = "\n".join(fields) if fields else "invoice_number\nvendor\ndate\namount"

    prompt = f"""
Extract structured data in JSON format.

Fields:
{field_str}

Text:
{text}
"""
    raw_output = runner.generate(prompt)

    # Attempt to parse raw_output as JSON directly
    try:
        return json.loads(raw_output)
    except json.JSONDecodeError:
        # Fallback regex extraction if raw LLM response contained surrounding prose or code blocks
        json_match = re.search(r"\{.*\}", raw_output, re.DOTALL)
        if json_match:
            try:
                return json.loads(json_match.group(0))
            except json.JSONDecodeError:
                pass
        
        # Line-by-line fallback parsing
        result = {}
        for line in raw_output.splitlines():
            if ":" in line:
                key, val = line.split(":", 1)
                clean_key = key.strip().strip('"').strip("'")
                clean_val = val.strip().strip('"').strip("'").rstrip(",")
                if clean_val.isdigit():
                    result[clean_key] = int(clean_val)
                else:
                    try:
                        result[clean_key] = float(clean_val)
                    except ValueError:
                        result[clean_key] = clean_val
        return result
