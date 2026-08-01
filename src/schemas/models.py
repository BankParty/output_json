"""
Pydantic data models for structured output validation.
"""

from pydantic import BaseModel, Field
from typing import Optional

class Invoice(BaseModel):
    invoice_number: str = Field(..., description="Unique invoice number")
    vendor: str = Field(..., description="Vendor or company name")
    date: str = Field(..., description="Date of the invoice")
    amount: float = Field(..., description="Total invoice amount")

class PatientRecord(BaseModel):
    patient_name: str = Field(..., description="Full name of the patient")
    age: int = Field(..., description="Patient age")
    diagnosis: str = Field(..., description="Medical diagnosis")
    hospital: str = Field(..., description="Hospital or clinic name")
