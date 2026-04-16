# gmail_workflow.py
# Contains the Gmail Agent and its tool loop.
# gmail_workflow() is the entry point called by the Master Agent.

import json
from llm import call_llm
from tools import get_unread_emails

SYSTEM_PROMPT = (
    "You are a Gmail assistant. You help users manage their email. "
    "Use the get_unread_emails tool to fetch emails, then summarize them yourself in a clear, readable format."
)

# Tool schemas tell Claude what tools are available and how to call them.
GMAIL_TOOLS = [
    {
        "name": "get_unread_emails",
        "description": "Fetch the user's unread emails. Returns a list of email objects.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
]

# Maps tool names to their actual Python functions.
def call_get_unread_emails(inputs):
    return get_unread_emails()

TOOL_MAP = {
    "get_unread_emails": call_get_unread_emails,
}


def gmail_workflow(task: str) -> str:
    """
    Entry point for the Gmail subworkflow.
    Runs the Gmail Agent loop until it produces a final text response.
    """
    # TODO: implement the agent loop
    #
    # Hint: this follows the exact same pattern as master_agent() in master_agent.py.
    # 1. Build an initial messages list from the task string.
    # 2. Loop: call call_llm() with GMAIL_TOOLS and SYSTEM_PROMPT.
    # 3. If stop_reason == "tool_use", execute the tool via TOOL_MAP and feed results back.
    # 4. Otherwise, extract and return the final text block.
    pass
