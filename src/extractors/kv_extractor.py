"""
Key-Value Structured Output Extractor.
"""

import json
import re
from typing import Dict, Any, Optional
from src.models_loader import ModelRunner

def extract_kv(
    text: str,
    runner: Optional[ModelRunner] = None
) -> Dict[str, Any]:
    """
    Extract key-value pairs from the given text.

    Args:
        text (str): Input text containing labeled information.
        runner (ModelRunner, optional): Custom ModelRunner instance.

    Returns:
        Dict[str, Any]: Dictionary of extracted Key-Value pairs.
    """
    if runner is None:
        runner = ModelRunner()

    prompt = f"""
Extract key-value pairs from the following text into JSON format.

Text:
{text}
"""
    raw_output = runner.generate(prompt)

    try:
        return json.loads(raw_output)
    except json.JSONDecodeError:
        json_match = re.search(r"\{.*\}", raw_output, re.DOTALL)
        if json_match:
            try:
                return json.loads(json_match.group(0))
            except json.JSONDecodeError:
                pass
        
        # Line parsing fallback
        kv_dict = {}
        for line in text.splitlines():
            line = line.strip()
            if ":" in line:
                k, v = line.split(":", 1)
                k_str = k.strip()
                v_str = v.strip()
                if v_str.isdigit():
                    kv_dict[k_str] = int(v_str)
                else:
                    kv_dict[k_str] = v_str
        return kv_dict
