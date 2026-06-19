"""
config.py
Handles loading the environment variables from the .env file.
It verifies that the necessary Gemini API key is present before the application runs.
"""

import os
import sys
from dotenv import load_dotenv

# Load the environment variables from a .env file if it exists in the current folder.
load_dotenv()

# Retrieve the API key from the environment variables.
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Check if the API key is missing or is still the default placeholder value.
if not GEMINI_API_KEY or GEMINI_API_KEY.strip() == "" or GEMINI_API_KEY == "your_key_here":
    print("\n[Error] Missing Gemini API Key!")
    print("Please follow these steps to configure it:")
    print("  1. Copy '.env.example' to a new file named '.env' in this directory.")
    print("  2. Open the '.env' file in a text editor.")
    print("  3. Replace 'your_key_here' with your real Gemini API key.")
    print("  4. Save the file and run the application again.\n")
    # Exit gracefully without showing a traceback/crash.
    sys.exit(1)

