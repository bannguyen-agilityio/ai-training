from models import ResearchState, StateUpdate, ask_llm
from prompts import RESEARCH_REPORT_PROMPT_TEMPLATE


def write_research_report(state: ResearchState) -> StateUpdate:
    """Write a research report based on the summarized search results."""
    prompt = RESEARCH_REPORT_PROMPT_TEMPLATE.format(
        research_summary=state["research_summary"],
        user_question=state["user_question"],
    )
    return {"final_report": ask_llm(prompt)}
