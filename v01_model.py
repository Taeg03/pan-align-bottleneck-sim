"""
v0.1_literature_model: Frozen baseline pipeline and sensitivity parameters.
Documented architectural sensitivity assumptions based on genomics alignment literature.
"""

from typing import Dict, List
from model import PipelineStage, PipelineModel, HardwareParams, WorkloadParams

# One-sentence justifications for each stage assumption in v0.1:
JUSTIFICATIONS: Dict[str, str] = {
    "Seeding": "Seeding is memory-bandwidth sensitive due to random memory access across massive index and suffix array lookups.",
    "Chaining": "Chaining is divergence and load-imbalance sensitive because non-uniform seed anchor density causes execution skew across parallel processing units.",
    "Pairwise Extension": "Pairwise Extension (WFA) is frontier-sensitive because high error rates and sequence divergence cause the active edit distance dynamic programming wavefront size to expand dynamically.",
    "Graph Alignment": "Graph alignment is communication-sensitive due to non-linear graph topology traversals across distributed processing elements requiring frequent node synchronization.",
}

V01_STAGE_CONFIGS: List[Dict] = [
    {
        "name": "Seeding",
        "base_time": 40.0,
        "memory_sensitivity": 0.85,
        "compute_sensitivity": 0.10,
        "communication_sensitivity": 0.05,
        "load_imbalance_sensitivity": 0.0,
        "branch_divergence_sensitivity": 0.0,
        "frontier_sensitivity": 0.0,
        "graph_branching_sensitivity": 0.0,
    },
    {
        "name": "Chaining",
        "base_time": 25.0,
        "memory_sensitivity": 0.20,
        "compute_sensitivity": 0.40,
        "communication_sensitivity": 0.10,
        "load_imbalance_sensitivity": 0.15,
        "branch_divergence_sensitivity": 0.15,
        "frontier_sensitivity": 0.0,
        "graph_branching_sensitivity": 0.0,
    },
    {
        "name": "Pairwise Extension",
        "base_time": 35.0,
        "memory_sensitivity": 0.15,
        "compute_sensitivity": 0.65,
        "communication_sensitivity": 0.10,
        "load_imbalance_sensitivity": 0.0,
        "branch_divergence_sensitivity": 0.0,
        "frontier_sensitivity": 0.10,
        "graph_branching_sensitivity": 0.0,
    },
    {
        "name": "Graph Alignment",
        "base_time": 50.0,
        "memory_sensitivity": 0.15,
        "compute_sensitivity": 0.20,
        "communication_sensitivity": 0.50,
        "load_imbalance_sensitivity": 0.0,
        "branch_divergence_sensitivity": 0.15,
        "frontier_sensitivity": 0.05,
        "graph_branching_sensitivity": 0.10,
    },
]

def get_v01_model(wl_dict: Dict = None) -> PipelineModel:
    """Return a fresh instance of the frozen v0.1 literature model."""
    stages = [PipelineStage(**cfg) for cfg in V01_STAGE_CONFIGS]
    hw = HardwareParams(
        memory_bandwidth=1.0,
        compute_throughput=1.0,
        communication_bandwidth=1.0,
        communication_latency=1.0,
        pe_count=1.0,
        cache_factor=1.0,
    )
    wl_params = {
        "frontier_width": 1.0,
        "load_imbalance": 0.0,
        "branch_divergence": 0.0,
        "graph_branching_factor": 1.0,
    }
    if wl_dict:
        wl_params.update(wl_dict)
    wl = WorkloadParams(**wl_params)
    return PipelineModel(stages=stages, hw_params=hw, wl_params=wl)
