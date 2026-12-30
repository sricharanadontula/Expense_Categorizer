from dotenv import load_dotenv

# Load environment variables first
load_dotenv()

from langfuse import get_client
from langfuse.langchain import CallbackHandler

# Initialize Langfuse
langfuse = get_client()

# Initialize callback handler
langfuse_handler = CallbackHandler()

# Verify connection
if langfuse.auth_check():
    print("Langfuse connected successfully!")
else:
    print("Langfuse authentication failed!")