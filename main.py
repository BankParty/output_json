"""
Main Entry Point for Structured Output Demo Application.
"""

import sys
import os

# Ensure src package is on Python path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.pipeline import structured_output_demo

def main():
    print("==========================================================")
    print(" Structured Output Types with Open Source LLMs - Demo ")
    print("==========================================================\n")
    
    results = structured_output_demo()
    
    print("\n==========================================================")
    print(" All Structured Output Demonstrations Completed Successfully!")
    print("==========================================================")

if __name__ == "__main__":
    main()
