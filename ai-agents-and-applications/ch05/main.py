# LangGraph ships partially typed signatures. These two rules are relaxed in this file only.
# pyright: reportMissingTypeStubs=false, reportUnknownMemberType=false
import sys
from typing import Literal

from agents.assistant_selector import select_assistant
from agents.report_writer import write_research_report
from agents.web_researcher import (
    evaluate_search_relevance,
    generate_search_queries,
    perform_web_searches,
    summarize_search_results,
)
from langgraph.graph import END, StateGraph
from langgraph.graph.state import CompiledStateGraph
from models import ResearchState

MAX_ITERATIONS = 3
DEFAULT_QUESTION = "What can you tell me about Astorga's roman spas"

Route = Literal["generate_search_queries", "write_research_report"]
# ty does not see the `__required_keys__`/`__optional_keys__` attributes that LangGraph's
# state bound expects on a TypedDict, so it rejects valid state types. Ignored per line.
ResearchGraph = StateGraph[ResearchState, None, ResearchState, ResearchState]  # ty: ignore[invalid-type-arguments]
CompiledResearchGraph = CompiledStateGraph[
    ResearchState, None, ResearchState, ResearchState  # ty: ignore[invalid-type-arguments]
]


def route_based_on_relevance(state: ResearchState) -> Route:
    """Choose between new search queries and report writing."""
    iteration_count = state["iteration_count"]

    if iteration_count >= MAX_ITERATIONS:
        print(
            f"Reached maximum iterations ({iteration_count}). Writing report with current results."
        )
        return "write_research_report"

    if state["should_regenerate_queries"]:
        print(f"Iteration {iteration_count}: Regenerating search queries.")
        return "generate_search_queries"

    print(f"Iteration {iteration_count}: Search results are relevant. Writing report.")
    return "write_research_report"


def create_research_graph() -> ResearchGraph:
    """Create the LangGraph research graph that coordinates the agents."""
    graph: ResearchGraph = StateGraph(ResearchState)  # ty: ignore[invalid-argument-type]

    graph.add_node("select_assistant", select_assistant)
    graph.add_node("generate_search_queries", generate_search_queries)
    graph.add_node("perform_web_searches", perform_web_searches)
    graph.add_node("summarize_search_results", summarize_search_results)
    graph.add_node("evaluate_search_relevance", evaluate_search_relevance)
    graph.add_node("write_research_report", write_research_report)

    graph.set_entry_point("select_assistant")
    graph.add_edge("select_assistant", "generate_search_queries")
    graph.add_edge("generate_search_queries", "perform_web_searches")
    graph.add_edge("perform_web_searches", "summarize_search_results")
    graph.add_edge("summarize_search_results", "evaluate_search_relevance")
    graph.add_conditional_edges("evaluate_search_relevance", route_based_on_relevance)
    graph.add_edge("write_research_report", END)

    return graph


def run_research(question: str) -> str:
    """Run the research graph and return the final report."""
    app: CompiledResearchGraph = create_research_graph().compile()

    initial_state = ResearchState(
        user_question=question,
        assistant_info=None,
        search_queries=None,
        search_results=None,
        search_summaries=None,
        research_summary=None,
        final_report=None,
        used_fallback_search=False,
        relevance_evaluation=None,
        should_regenerate_queries=None,
        iteration_count=0,
    )

    result = app.invoke(initial_state)
    return str(result["final_report"])


if __name__ == "__main__":
    print(run_research(" ".join(sys.argv[1:]) or DEFAULT_QUESTION))
