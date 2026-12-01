"""LLM access and the typed shapes that flow through the research graph."""

import os
from typing import NotRequired, TypedDict

from dotenv import load_dotenv
from langchain_core.language_models import LanguageModelInput
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

load_dotenv()


def get_llm() -> ChatOpenAI:
    return ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-5-nano"),
        base_url=os.getenv("OPENAI_BASE_URL"),
    )


def ask_llm(prompt: LanguageModelInput) -> str:
    """Send a prompt to the model and return the reply as plain text."""
    return (get_llm() | StrOutputParser()).invoke(prompt)


class AssistantInfo(TypedDict):
    assistant_type: str
    assistant_instructions: str
    user_question: str


class SearchQuery(TypedDict):
    search_query: str
    user_question: str


class SearchResult(TypedDict):
    result_url: str
    search_query: str
    user_question: str
    is_fallback: bool


class SearchSummary(TypedDict):
    summary: str
    result_url: str
    user_question: str
    is_fallback: bool


class RelevanceEvaluation(TypedDict):
    relevance_percentage: float
    explanation: NotRequired[str]
    relevant_count: NotRequired[int]
    total_count: NotRequired[int]


class ResearchState(TypedDict):
    """Full state of the graph."""

    user_question: str
    assistant_info: AssistantInfo | None
    search_queries: list[SearchQuery] | None
    search_results: list[SearchResult] | None
    search_summaries: list[SearchSummary] | None
    research_summary: str | None
    final_report: str | None
    used_fallback_search: bool
    relevance_evaluation: RelevanceEvaluation | None
    should_regenerate_queries: bool | None
    iteration_count: int


class StateUpdate(TypedDict, total=False):
    """Partial state returned by a node. Keys match ``ResearchState``."""

    assistant_info: AssistantInfo
    search_queries: list[SearchQuery]
    search_results: list[SearchResult]
    search_summaries: list[SearchSummary]
    research_summary: str
    final_report: str
    used_fallback_search: bool
    relevance_evaluation: RelevanceEvaluation | None
    should_regenerate_queries: bool | None
    iteration_count: int
