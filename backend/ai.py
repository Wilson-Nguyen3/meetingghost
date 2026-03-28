import os
from openai import OpenAI

# Initialize with environment variable
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_meeting_assets(transcript):
    # This is a mock response for initial testing
    return {
        "summary": "The team discussed the project timeline and agreed to use Flask for the backend.",
        "action_items": ["Setup GitHub repo", "Register OpenAI API key"],
        "draft_email": "Hi Team, here is the summary..."
    }