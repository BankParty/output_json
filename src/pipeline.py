"""
Unified Pipeline & Schema Validation for Structured Outputs.
"""

import json
from typing import Type, Any, Dict, Union, Optional
from pydantic import BaseModel, ValidationError

from src.extractors.json_extractor import extract_json
from src.extractors.kv_extractor import extract_kv
from src.extractors.table_extractor import extract_table
from src.extractors.sql_extractor import extract_sql
from src.schemas.models import Invoice, PatientRecord
from src.models_loader import ModelRunner

def validate_schema(data: Union[Dict[str, Any], str], model_cls: Type[BaseModel]) -> BaseModel:
    """
    Validates a dictionary or JSON string against a target Pydantic schema model.

    Args:
        data (Union[Dict[str, Any], str]): Output data to validate.
        model_cls (Type[BaseModel]): Pydantic model class.

    Returns:
        BaseModel: Validated Pydantic model instance.

    Raises:
        ValidationError: If schema verification fails.
    """
    if isinstance(data, str):
        parsed_data = json.loads(data)
    else:
        parsed_data = dict(data)

    # Normalize key names to match snake_case model fields
    normalized_data = {}
    for k, v in parsed_data.items():
        if not k or k.lower() in ["text", "fields"]:
            continue
        norm_k = k.lower().strip().replace(" ", "_")
        if norm_k == "invoice_number" and v is not None:
            v = str(v)
        normalized_data[norm_k] = v

    return model_cls(**normalized_data)

def structured_output_demo(
    invoice_text: Optional[str] = None,
    runner: Optional[ModelRunner] = None
) -> Dict[str, Any]:
    """
    Executes end-to-end demo pipeline showing all structured output extraction types.
    """
    if invoice_text is None:
        invoice_text = """
Invoice Number: 2345
Vendor: Amazon
Date: 12 Jan 2026
Amount: 4500
"""

    if runner is None:
        runner = ModelRunner()

    print("--- 1. JSON Structured Output ---")
    json_output = extract_json(invoice_text, runner=runner)
    print("JSON Output:", json_output)

    print("\n--- 2. Schema Validation ---")
    try:
        validated_invoice = validate_schema(json_output, Invoice)
        print("Pydantic Validated Invoice:", validated_invoice)
    except ValidationError as e:
        print("Schema Validation Failed:", e)
        validated_invoice = None

    print("\n--- 3. Key-Value Extraction ---")
    kv_text = """
Patient Name: John Smith
Age: 34
Diagnosis: Diabetes
Hospital: Apollo
"""
    kv_output = extract_kv(kv_text, runner=runner)
    print("KV Output:", kv_output)
    try:
        validated_patient = validate_schema(kv_output, PatientRecord)
        print("Pydantic Validated Patient:", validated_patient)
    except ValidationError as e:
        print("Patient Validation Warning:", e)

    print("\n--- 4. Table Output Generation ---")
    table_text = """
Product A price 20
Product B price 30
Product C price 40
"""
    table_output = extract_table(table_text, columns=["Product", "Price"], runner=runner)
    print("Table Output:\n" + table_output)

    print("\n--- 5. Text-to-SQL Output ---")
    sql_query = extract_sql("Show total sales for vendor Amazon", runner=runner)
    print("SQL Query:\n" + sql_query)

    return {
        "json_output": json_output,
        "validated_invoice": validated_invoice,
        "kv_output": kv_output,
        "table_output": table_output,
        "sql_query": sql_query
    }
