import json
from pathlib import Path
from dataclasses import dataclass


@dataclass
class MockTranscript:
    text: str
    timestamps: dict[str, float]


@dataclass
class MockVisionArtifacts:
    objects: list[str]
    graphs: list[dict]
    ocr_text: str


def mock_ingest_video(video_path: str) -> tuple[MockTranscript, MockVisionArtifacts]:
    """Mock video processing that simulates extraction without real models."""

    transcript = MockTranscript(
        text="This video demonstrates local AI-powered video analysis. "
        "We see various objects and text elements throughout the frame. "
        "The system can transcribe spoken content and extract visual information offline.",
        timestamps={
            "00:00:00": 0.0,
            "00:00:05": 5.0,
            "00:00:10": 10.0,
            "00:00:20": 20.0,
        },
    )

    vision = MockVisionArtifacts(
        objects=["person", "desk", "monitor", "keyboard", "laptop"],
        graphs=[
            {
                "type": "line_chart",
                "title": "Performance Metrics",
                "description": "Time series data showing trend over time.",
            },
            {
                "type": "bar_chart",
                "title": "Category Distribution",
                "description": "Comparative analysis of categories.",
            },
        ],
        ocr_text="Intel Query AI v0.1 Local Demo",
    )

    return transcript, vision
