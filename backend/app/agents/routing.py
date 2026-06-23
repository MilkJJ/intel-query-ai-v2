"""Mock query router and clarification logic."""
from dataclasses import dataclass


@dataclass
class RoutingDecision:
    route: str  # "transcription" | "vision" | "generation" | "summary"
    confidence: float
    needs_clarification: bool
    clarification_options: list[str]


def classify_intent(query: str) -> RoutingDecision:
    """Route incoming query to appropriate handler."""

    query_lower = query.lower()

    if any(word in query_lower for word in ["transcribe", "transcript", "speech"]):
        return RoutingDecision(
            route="transcription",
            confidence=0.92,
            needs_clarification=False,
            clarification_options=[],
        )

    if any(word in query_lower for word in ["object", "what ", "shown"]):
        return RoutingDecision(
            route="vision",
            confidence=0.88,
            needs_clarification=False,
            clarification_options=[],
        )

    if any(word in query_lower for word in ["graph", "chart", "plot"]):
        return RoutingDecision(
            route="vision",
            confidence=0.85,
            needs_clarification=True,
            clarification_options=[
                "Detect all graph-like structures?",
                "Focus on specific chart types?",
            ],
        )

    if any(word in query_lower for word in ["pdf", "powerpoint", "ppt"]):
        return RoutingDecision(
            route="generation",
            confidence=0.90,
            needs_clarification=False,
            clarification_options=[],
        )

    if any(
        word in query_lower
        for word in ["summarize", "summary", "key point", "main idea"]
    ):
        return RoutingDecision(
            route="summary",
            confidence=0.83,
            needs_clarification=True,
            clarification_options=[
                "Generate PDF summary?",
                "Generate PPT with key points?",
                "Just text summary?",
            ],
        )

    return RoutingDecision(
        route="summary",
        confidence=0.42,
        needs_clarification=True,
        clarification_options=[
            "Summarize the video transcript?",
            "List objects detected in the video?",
            "Generate a report?",
        ],
    )
