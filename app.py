import streamlit as st
import pandas as pd
from model import PipelineModel, HardwareParams, WorkloadParams
from plots import create_runtime_bar_chart
from defaults import ARCHITECTURE_PRESETS, BASELINE_WORKLOADS
from experiments import AutomatedExperimentSuite
from v01_model import get_v01_model, JUSTIFICATIONS

st.set_page_config(page_title="Pangenome Alignment Architecture Simulator", layout="wide")

st.title("Pangenome Alignment Architecture Tradeoff Simulator")

# Main Navigation Tabs
tab_interactive, tab_automated = st.tabs(["Interactive Simulator", "Automated Hypothesis Suite (v0.1)"])

with tab_interactive:
    st.sidebar.header("Architecture Preset")
    selected_arch = st.sidebar.selectbox(
        "Select Target Architecture Preset",
        options=list(ARCHITECTURE_PRESETS.keys()),
        index=0
    )

    # Manage architecture preset change in session state
    if "prev_arch" not in st.session_state or st.session_state["prev_arch"] != selected_arch:
        st.session_state["prev_arch"] = selected_arch
        preset = ARCHITECTURE_PRESETS[selected_arch]
        st.session_state["slider_mem"] = float(preset["memory_bandwidth"])
        st.session_state["slider_comp"] = float(preset["compute_throughput"])
        st.session_state["slider_comm_bw"] = float(preset["communication_bandwidth"])
        st.session_state["slider_comm_lat"] = float(preset["communication_latency"])
        st.session_state["slider_pe"] = int(preset["pe_count"])

    st.sidebar.header("Hardware Parameters")

    memory_bandwidth = st.sidebar.slider(
        "Memory Bandwidth",
        min_value=1.0, max_value=20.0,
        key="slider_mem",
        step=1.0, format="%.1fx"
    )
    compute_throughput = st.sidebar.slider(
        "Compute Throughput",
        min_value=1.0, max_value=20.0,
        key="slider_comp",
        step=1.0, format="%.1fx"
    )
    communication_bandwidth = st.sidebar.slider(
        "Communication Bandwidth",
        min_value=1.0, max_value=20.0,
        key="slider_comm_bw",
        step=1.0, format="%.1fx"
    )
    communication_latency = st.sidebar.slider(
        "Communication Latency",
        min_value=0.1, max_value=20.0,
        key="slider_comm_lat",
        step=0.1, format="%.1fx"
    )
    pe_count = st.sidebar.slider(
        "PE Count",
        min_value=1, max_value=512,
        key="slider_pe",
        step=1
    )

    st.sidebar.header("Workload Parameters")

    frontier_width = st.sidebar.slider(
        "Frontier Width", min_value=1, max_value=100, value=1, step=1
    )
    load_imbalance = st.sidebar.slider(
        "Load Imbalance", min_value=0.0, max_value=1.0, value=0.0, step=0.05
    )
    branch_divergence = st.sidebar.slider(
        "Branch Divergence", min_value=0.0, max_value=1.0, value=0.0, step=0.05
    )
    graph_branching_factor = st.sidebar.slider(
        "Graph Branching Factor", min_value=1, max_value=8, value=1, step=1
    )

    hw_params = HardwareParams(
        memory_bandwidth=memory_bandwidth,
        compute_throughput=compute_throughput,
        communication_bandwidth=communication_bandwidth,
        communication_latency=communication_latency,
        pe_count=float(pe_count),
    )

    wl_params = WorkloadParams(
        frontier_width=float(frontier_width),
        load_imbalance=load_imbalance,
        branch_divergence=branch_divergence,
        graph_branching_factor=float(graph_branching_factor),
    )

    model = PipelineModel(hw_params=hw_params, wl_params=wl_params)
    runtimes = model.get_stage_runtimes()
    bottleneck = model.get_dominant_bottleneck()

    st.subheader("Runtime Summary")
    st.write(f"**Total Pipeline Runtime:** {model.total_runtime():.2f}")
    st.markdown(f"**Current bottleneck:** {bottleneck}")

    st.write("### Stage Runtimes")
    for stage_name, stage_time in runtimes.items():
        st.write(f"- **{stage_name}:** {stage_time:.2f}")

    st.subheader("Runtime Breakdown")
    fig = create_runtime_bar_chart(runtimes)
    st.pyplot(fig)

    st.subheader("Sensitivity Experiments")
    col1, col2, col3, col4, col5 = st.columns(5)

    btn_mem = col1.button("Double Memory Bandwidth", key="btn_mem")
    btn_comp = col2.button("Double Compute", key="btn_comp")
    btn_comm = col3.button("Double Communication", key="btn_comm")
    btn_inf_comp = col4.button("Infinite Compute", key="btn_inf_comp")
    btn_inf_mem = col5.button("Infinite Memory", key="btn_inf_mem")

    if btn_mem:
        st.session_state["active_experiment"] = "Double Memory Bandwidth"
    elif btn_comp:
        st.session_state["active_experiment"] = "Double Compute"
    elif btn_comm:
        st.session_state["active_experiment"] = "Double Communication"
    elif btn_inf_comp:
        st.session_state["active_experiment"] = "Infinite Compute"
    elif btn_inf_mem:
        st.session_state["active_experiment"] = "Infinite Memory"

    active_experiment = st.session_state.get("active_experiment", None)
    exp_hw = None

    if active_experiment == "Double Memory Bandwidth":
        exp_hw = HardwareParams(
            memory_bandwidth=memory_bandwidth * 2.0,
            compute_throughput=compute_throughput,
            communication_bandwidth=communication_bandwidth,
            communication_latency=communication_latency,
            pe_count=float(pe_count),
        )
    elif active_experiment == "Double Compute":
        exp_hw = HardwareParams(
            memory_bandwidth=memory_bandwidth,
            compute_throughput=compute_throughput * 2.0,
            communication_bandwidth=communication_bandwidth,
            communication_latency=communication_latency,
            pe_count=float(pe_count),
        )
    elif active_experiment == "Double Communication":
        exp_hw = HardwareParams(
            memory_bandwidth=memory_bandwidth,
            compute_throughput=compute_throughput,
            communication_bandwidth=communication_bandwidth * 2.0,
            communication_latency=communication_latency,
            pe_count=float(pe_count),
        )
    elif active_experiment == "Infinite Compute":
        exp_hw = HardwareParams(
            memory_bandwidth=memory_bandwidth,
            compute_throughput=10000.0,
            communication_bandwidth=communication_bandwidth,
            communication_latency=communication_latency,
            pe_count=float(pe_count),
        )
    elif active_experiment == "Infinite Memory":
        exp_hw = HardwareParams(
            memory_bandwidth=10000.0,
            compute_throughput=compute_throughput,
            communication_bandwidth=communication_bandwidth,
            communication_latency=communication_latency,
            pe_count=float(pe_count),
        )

    if active_experiment and exp_hw:
        exp_model = PipelineModel(hw_params=exp_hw, wl_params=wl_params)
        exp_runtimes = exp_model.get_stage_runtimes()
        exp_total = exp_model.total_runtime()
        exp_bottleneck = exp_model.get_dominant_bottleneck()

        st.success(
            f"**Experiment Result ({active_experiment}):**\n\n"
            f"- **New Total Runtime:** {exp_total:.2f}\n"
            f"- **New Dominant Bottleneck:** {exp_bottleneck}"
        )

        st.subheader(f"Experiment Chart ({active_experiment})")
        fig_exp = create_runtime_bar_chart(exp_runtimes)
        st.pyplot(fig_exp)

with tab_automated:
    st.header("Research Synthesis Hypothesis Testing Suite (`v0.1_literature_model`)")
    st.caption("Note: Qualitative hypothesis-testing model. Sensitivity parameters and outputs are model-predicted assumptions.")

    suite = AutomatedExperimentSuite(output_dir="output_plots")

    if st.button("Run Full 5 Research Experiments & Robustness Check", type="primary"):
        with st.spinner("Running experiment sweeps and rendering plots..."):
            exp1_data = suite.run_experiment1_bottleneck_migration()
            exp2_data = suite.run_experiment2_workload_sensitivity()
            exp3_df = suite.run_experiment3_static_vs_oracle()
            exp4_df = suite.run_experiment4_imperfect_prediction()
            exp5_df = suite.run_experiment5_prediction_overhead()
            robustness_df = suite.run_workload_robustness_analysis()
            suite.generate_plots(exp1_data, exp2_data, exp3_df, exp4_df, exp5_df)

        st.success("Experiment Suite Execution Complete!")

        st.subheader("1. Bottleneck Migration (Resource Scaling Sweeps)")
        st.write("**Memory Bandwidth Scaling**")
        st.dataframe(exp1_data["memory"], width="stretch")
        st.write("**Compute Throughput Scaling**")
        st.dataframe(exp1_data["compute"], width="stretch")
        st.write("**Communication Bandwidth Scaling**")
        st.dataframe(exp1_data["comm"], width="stretch")
        st.write("**PE Count Scaling**")
        st.dataframe(exp1_data["pe"], width="stretch")

        st.subheader("2. Workload Sensitivity")
        st.write("**Frontier Width Sweep**")
        st.dataframe(exp2_data["frontier"], width="stretch")

        st.subheader("3. Static vs. Oracle Adaptation")
        st.dataframe(exp3_df, width="stretch")

        st.subheader("4. Imperfect Prediction Robustness")
        st.dataframe(exp4_df, width="stretch")

        st.subheader("5. Prediction Cost Overhead")
        st.dataframe(exp5_df, width="stretch")

        st.subheader("6. Workload Robustness Analysis (4 Baseline Workloads)")
        st.dataframe(robustness_df, width="stretch")
