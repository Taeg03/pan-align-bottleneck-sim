"""
Modular pipeline stage objects and architecture cost model structures.
"""

from typing import List, Dict
from defaults import DEFAULT_STAGES, DEFAULT_HARDWARE, DEFAULT_WORKLOAD


class HardwareParams:
    """Represents global hardware architecture parameters."""

    def __init__(
        self,
        memory_bandwidth: float = 1.0,
        compute_throughput: float = 1.0,
        communication_bandwidth: float = 1.0,
        communication_latency: float = 1.0,
        pe_count: float = 1.0,
        cache_factor: float = 1.0,
    ):
        self.memory_bandwidth = max(0.0001, memory_bandwidth)
        self.compute_throughput = max(0.0001, compute_throughput)
        self.communication_bandwidth = max(0.0001, communication_bandwidth)
        self.communication_latency = max(0.0001, communication_latency)
        self.pe_count = max(1.0, pe_count)
        self.cache_factor = max(0.0001, cache_factor)


class WorkloadParams:
    """Represents workload and algorithmic parameters."""

    def __init__(
        self,
        frontier_width: float = 1.0,
        load_imbalance: float = 0.0,
        branch_divergence: float = 0.0,
        graph_branching_factor: float = 1.0,
    ):
        self.frontier_width = max(1.0, frontier_width)
        self.load_imbalance = max(0.0, min(1.0, load_imbalance))
        self.branch_divergence = max(0.0, min(1.0, branch_divergence))
        self.graph_branching_factor = max(1.0, graph_branching_factor)


class PipelineStage:
    """Represents a single stage in the pangenome alignment pipeline with distinct sensitivities."""

    def __init__(
        self,
        name: str,
        base_time: float,
        memory_sensitivity: float = 0.33,
        compute_sensitivity: float = 0.33,
        communication_sensitivity: float = 0.34,
        load_imbalance_sensitivity: float = 0.0,
        branch_divergence_sensitivity: float = 0.0,
        frontier_sensitivity: float = 0.0,
        graph_branching_sensitivity: float = 0.0,
        **kwargs,
    ):
        self.name = name
        self.base_time = base_time
        self.memory_sensitivity = memory_sensitivity
        self.compute_sensitivity = compute_sensitivity
        self.communication_sensitivity = communication_sensitivity
        self.load_imbalance_sensitivity = load_imbalance_sensitivity
        self.branch_divergence_sensitivity = branch_divergence_sensitivity
        self.frontier_sensitivity = frontier_sensitivity
        self.graph_branching_sensitivity = graph_branching_sensitivity

    def compute_runtime(self, hw: HardwareParams = None, wl: WorkloadParams = None) -> float:
        """Calculate the scaled runtime for this stage based on hardware and workload parameters."""
        if hw is None:
            hw = HardwareParams()
        if wl is None:
            wl = WorkloadParams()

        mem_term = self.memory_sensitivity / hw.memory_bandwidth
        effective_pe = max(1.0, min(wl.frontier_width, hw.pe_count))
        compute_term = self.compute_sensitivity / (hw.compute_throughput * effective_pe)
        comm_term = (self.communication_sensitivity * hw.communication_latency) / hw.communication_bandwidth
        cache_factor = 1.0 / hw.cache_factor

        # Workload scaling
        frontier_scale = 1.0 + self.frontier_sensitivity * (wl.frontier_width - 1.0)
        imbalance_scale = 1.0 + self.load_imbalance_sensitivity * wl.load_imbalance * 4.0
        divergence_scale = 1.0 + self.branch_divergence_sensitivity * wl.branch_divergence * 4.0
        branching_scale = 1.0 + self.graph_branching_sensitivity * (wl.graph_branching_factor - 1.0)

        workload_multiplier = frontier_scale * imbalance_scale * divergence_scale * branching_scale

        return self.base_time * (mem_term + compute_term + comm_term) * cache_factor * workload_multiplier


class PipelineModel:
    """Container for the pangenome alignment pipeline model."""

    def __init__(
        self,
        stages: List[PipelineStage] = None,
        hw_params: HardwareParams = None,
        wl_params: WorkloadParams = None,
    ):
        if stages is None:
            stages = [PipelineStage(**stage_dict) for stage_dict in DEFAULT_STAGES]
        self.stages = stages
        self.hw_params = hw_params if hw_params is not None else HardwareParams(**DEFAULT_HARDWARE)
        self.wl_params = wl_params if wl_params is not None else WorkloadParams(**DEFAULT_WORKLOAD)

    def get_stage_runtimes(
        self, hw_params: HardwareParams = None, wl_params: WorkloadParams = None
    ) -> Dict[str, float]:
        """Return runtime of each stage with given hardware and workload parameters."""
        hw = hw_params if hw_params is not None else self.hw_params
        wl = wl_params if wl_params is not None else self.wl_params
        return {stage.name: stage.compute_runtime(hw, wl) for stage in self.stages}

    def total_runtime(
        self, hw_params: HardwareParams = None, wl_params: WorkloadParams = None
    ) -> float:
        """Return total runtime as the sum of stage runtimes."""
        hw = hw_params if hw_params is not None else self.hw_params
        wl = wl_params if wl_params is not None else self.wl_params
        return sum(stage.compute_runtime(hw, wl) for stage in self.stages)

    def get_dominant_bottleneck(
        self, hw_params: HardwareParams = None, wl_params: WorkloadParams = None
    ) -> str:
        """Return the stage name with the highest runtime."""
        runtimes = self.get_stage_runtimes(hw_params, wl_params)
        if not runtimes:
            return "None"
        return max(runtimes, key=runtimes.get)




