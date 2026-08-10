"""
CLI Runner for the Research Synthesis Experiment Suite.
Executes Experiments 1 through 5, Workload Robustness Analysis across 4 Baseline Workloads,
prints data tables & text summary to stdout, saves plots to output_plots/, and writes out.txt.
"""

import sys
import os
from experiments import AutomatedExperimentSuite


def main():
    suite = AutomatedExperimentSuite(output_dir="output_plots")
    output_lines = []

    def log(text=""):
        print(text)
        output_lines.append(text)

    log("=" * 80)
    log(" PANGENOME ALIGNMENT ARCHITECTURE SIMULATOR: RESEARCH SYNTHESIS SUITE ")
    log(" Model Version: v0.1_literature_model (Qualitative Hypothesis-Testing Model) ")
    log(" Note: All coefficients & outputs represent model-predicted qualitative assumptions. ")
    log("=" * 80)
    log()

    # Experiment 1: Bottleneck Migration
    log("--- EXPERIMENT 1: BOTTLENECK MIGRATION ---")
    exp1_data = suite.run_experiment1_bottleneck_migration()

    log("\n[1A. Memory Bandwidth Scaling]")
    log(exp1_data["memory"].to_string(index=False))

    log("\n[1B. Compute Throughput Scaling]")
    log(exp1_data["compute"].to_string(index=False))

    log("\n[1C. Communication Bandwidth Scaling]")
    log(exp1_data["comm"].to_string(index=False))

    log("\n[1D. PE Count Scaling]")
    log(exp1_data["pe"].to_string(index=False))
    log()

    # Experiment 2: Workload Sensitivity
    log("--- EXPERIMENT 2: WORKLOAD SENSITIVITY ---")
    exp2_data = suite.run_experiment2_workload_sensitivity()

    log("\n[2A. Frontier Width Sweep]")
    log(exp2_data["frontier"].to_string(index=False))

    log("\n[2B. Graph Branching Factor Sweep]")
    log(exp2_data["branching"].to_string(index=False))

    log("\n[2C. Load Imbalance Sweep]")
    log(exp2_data["imbalance"].to_string(index=False))

    log("\n[2D. Branch Divergence Sweep]")
    log(exp2_data["divergence"].to_string(index=False))
    log()

    # Experiment 3: Static vs Oracle Adaptation
    log("--- EXPERIMENT 3: STATIC VS ORACLE ADAPTATION ---")
    exp3_df = suite.run_experiment3_static_vs_oracle()
    log(exp3_df.to_string(index=False))

    from model import HardwareParams, WorkloadParams
    from v01_model import get_v01_model
    static_hw = HardwareParams(memory_bandwidth=1.0, compute_throughput=1.0, communication_bandwidth=1.0, pe_count=16.0)
    model = get_v01_model()
    test_frontiers = [1, 2, 5, 10, 20, 50, 100]
    total_static = sum(model.total_runtime(hw_params=static_hw, wl_params=WorkloadParams(frontier_width=float(fw))) for fw in test_frontiers)
    total_oracle = sum(exp3_df["Oracle Runtime"])
    oracle_speedup = ((total_static - total_oracle) / total_static) * 100.0

    log(f"\nStatic Baseline Runtime: {total_static:.2f}")
    log(f"Oracle Total Runtime:    {total_oracle:.2f}")
    log(f"Oracle Overall Speedup:  {oracle_speedup:.1f}%")
    log()

    # Experiment 4: Imperfect Prediction (Fixed Metric)
    log("--- EXPERIMENT 4: IMPERFECT PREDICTION (METRIC FIXED) ---")
    exp4_df = suite.run_experiment4_imperfect_prediction()
    log(exp4_df.to_string(index=False))
    log()

    # Experiment 5: Prediction Overhead
    log("--- EXPERIMENT 5: PREDICTION OVERHEAD ---")
    exp5_df = suite.run_experiment5_prediction_overhead()
    log(exp5_df.to_string(index=False))
    log()

    # Workload Robustness Analysis across 4 Baseline Workloads
    log("--- WORKLOAD ROBUSTNESS ANALYSIS (4 BASELINE WORKLOADS) ---")
    robustness_df = suite.run_workload_robustness_analysis()
    log(robustness_df.to_string(index=False))
    log()

    # Generate Plots
    log("--- GENERATING PLOTS ---")
    suite.generate_plots(exp1_data, exp2_data, exp3_df, exp4_df, exp5_df)
    log(f"Plots saved successfully to: {os.path.abspath('output_plots')}")
    log()

    # Write complete transcript to out.txt
    out_filepath = "out.txt"
    with open(out_filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(output_lines))
    log(f"Full execution transcript saved to: {os.path.abspath(out_filepath)}")


if __name__ == "__main__":
    main()
