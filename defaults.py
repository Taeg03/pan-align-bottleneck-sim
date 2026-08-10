DEFAULT_STAGES = [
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


DEFAULT_HARDWARE = {
    "memory_bandwidth": 1.0,
    "compute_throughput": 1.0,
    "communication_bandwidth": 1.0,
    "communication_latency": 1.0,
    "pe_count": 1.0,
    "cache_factor": 1.0,
}

DEFAULT_WORKLOAD = {
    "frontier_width": 1.0,
    "load_imbalance": 0.0,
    "branch_divergence": 0.0,
    "graph_branching_factor": 1.0,
}

BASELINE_WORKLOADS = {
    "Narrow / Low-Complexity": {
        "frontier_width": 1.0,
        "graph_branching_factor": 1.0,
        "load_imbalance": 0.0,
        "branch_divergence": 0.0,
    },
    "Typical": {
        "frontier_width": 5.0,
        "graph_branching_factor": 2.0,
        "load_imbalance": 0.25,
        "branch_divergence": 0.25,
    },
    "Wide / High-Complexity": {
        "frontier_width": 20.0,
        "graph_branching_factor": 4.0,
        "load_imbalance": 0.50,
        "branch_divergence": 0.50,
    },
    "Highly Branched Graph": {
        "frontier_width": 5.0,
        "graph_branching_factor": 8.0,
        "load_imbalance": 0.25,
        "branch_divergence": 0.25,
    },
}

ARCHITECTURE_PRESETS = {
    "Custom": {
        "memory_bandwidth": 1.0,
        "compute_throughput": 1.0,
        "communication_bandwidth": 1.0,
        "communication_latency": 1.0,
        "pe_count": 1,
        "cache_factor": 1.0,
    },
    "CPU": {
        "memory_bandwidth": 1.0,
        "compute_throughput": 1.0,
        "communication_bandwidth": 1.0,
        "communication_latency": 1.0,
        "pe_count": 16,
        "cache_factor": 1.5,
    },
    "GPU": {
        "memory_bandwidth": 10.0,
        "compute_throughput": 8.0,
        "communication_bandwidth": 4.0,
        "communication_latency": 2.0,
        "pe_count": 256,
        "cache_factor": 0.8,
    },
    "PIM": {
        "memory_bandwidth": 20.0,
        "compute_throughput": 2.0,
        "communication_bandwidth": 15.0,
        "communication_latency": 0.2,
        "pe_count": 64,
        "cache_factor": 1.0,
    },
    "Massively Parallel MIMD (PEZY/Tenstorrent)": {
        "memory_bandwidth": 12.0,
        "compute_throughput": 14.0,
        "communication_bandwidth": 16.0,
        "communication_latency": 0.4,
        "pe_count": 512,
        "cache_factor": 1.8,
    },
    "Future Adaptive Architecture": {
        "memory_bandwidth": 15.0,
        "compute_throughput": 15.0,
        "communication_bandwidth": 15.0,
        "communication_latency": 0.5,
        "pe_count": 128,
        "cache_factor": 2.0,
    },


}




