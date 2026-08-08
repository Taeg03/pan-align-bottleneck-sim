"""
Visualization module using matplotlib for pipeline stage runtimes.
"""

from typing import Dict
import matplotlib.pyplot as plt


def create_runtime_bar_chart(stage_runtimes: Dict[str, float]) -> plt.Figure:
    """Creates a horizontal bar chart displaying runtime for each pipeline stage."""
    fig, ax = plt.subplots(figsize=(8, 3.5))

    stages = list(stage_runtimes.keys())[::-1]
    runtimes = list(stage_runtimes.values())[::-1]

    bars = ax.barh(stages, runtimes, color="#3182bd", edgecolor="#1c4d78", height=0.5)

    ax.set_xlabel("Runtime (arbitrary cost units)", fontsize=10)
    ax.set_ylabel("Pipeline Stage", fontsize=10)
    ax.set_title("Stage Runtime Breakdown", fontsize=11, fontweight="bold")

    max_val = max(runtimes) if runtimes else 1.0
    for bar in bars:
        width = bar.get_width()
        ax.text(
            width + max_val * 0.01 + 0.1,
            bar.get_y() + bar.get_height() / 2,
            f"{width:.2f}",
            va="center",
            ha="left",
            fontsize=9,
        )

    ax.set_xlim(0, max_val * 1.15 + 1.0)
    plt.tight_layout()
    return fig

