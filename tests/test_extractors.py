"""
Unit tests for structured output extractors and schema validation.
"""

import sys
import os
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.extractors.json_extractor import extract_json
from src.extractors.kv_extractor import extract_kv
from src.extractors.table_extractor import extract_table
from src.extractors.sql_extractor import extract_sql
from src.schemas.models import Invoice, PatientRecord
from src.pipeline import validate_schema

def test_json_extractor():
    text = """
Invoice Number: 2345
Vendor: Amazon
Date: 12 Jan 2026
Amount: 4500
"""
    result = extract_json(text)
    assert isinstance(result, dict)
    assert str(result.get("invoice_number")) == "2345"
    assert result.get("vendor") == "Amazon"
    assert float(result.get("amount")) == 4500.0

def test_schema_validation_success():
    data = {
        "invoice_number": "2345",
        "vendor": "Amazon",
        "date": "12 Jan 2026",
        "amount": 4500.0
    }
    invoice = validate_schema(data, Invoice)
    assert invoice.invoice_number == "2345"
    assert invoice.vendor == "Amazon"
    assert invoice.amount == 4500.0

def test_kv_extractor():
    text = """
Patient Name: John Smith
Age: 34
Diagnosis: Diabetes
Hospital: Apollo
"""
    result = extract_kv(text)
    assert isinstance(result, dict)
    name = result.get("patient_name") or result.get("Patient Name")
    age = result.get("age") or result.get("Age")
    diagnosis = result.get("diagnosis") or result.get("Diagnosis")
    assert name == "John Smith"
    assert int(age) == 34
    assert diagnosis == "Diabetes"

def test_table_extractor():
    text = """
Product A price 20
Product B price 30
Product C price 40
"""
    output = extract_table(text, columns=["Product", "Price"])
    assert "A" in output
    assert "20" in output
    assert "Product" in output

def test_sql_extractor():
    question = "Show total sales for vendor Amazon"
    query = extract_sql(question)
    assert "SELECT" in query.upper()
    assert "invoices" in query.lower()
    assert "Amazon" in query
