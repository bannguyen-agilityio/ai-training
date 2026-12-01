from models import AssistantInfo, ResearchState, StateUpdate, ask_llm
from prompts import ASSISTANT_SELECTION_PROMPT_TEMPLATE
from pydantic import TypeAdapter
from utils.llm_json import parse_llm_json

ASSISTANT_INFO_ADAPTER = TypeAdapter(AssistantInfo)


def select_assistant(state: ResearchState) -> StateUpdate:
    """Select the appropriate research assistant based on the user question."""
    user_question = state["user_question"]
    prompt = ASSISTANT_SELECTION_PROMPT_TEMPLATE.format(user_question=user_question)
    response_text = ask_llm(prompt)

    try:
        assistant_info = parse_llm_json(response_text, ASSISTANT_INFO_ADAPTER, "{", "}")
    except ValueError as e:
        print(f"Error parsing assistant selection, using the default assistant: {e}")
        assistant_info = AssistantInfo(
            assistant_type="General research assistant",
            assistant_instructions=(
                "You are a general research AI assistant. Your main purpose is to draft "
                "comprehensive, informative, unbiased, and well-structured reports on given topics."
            ),
            user_question=user_question,
        )

    return {"assistant_info": assistant_info}
