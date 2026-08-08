# Pangenome Alignment Architecture Tradeoff Simulator

An educational and research simulator built in Python with Streamlit, pandas, and matplotlib to explore architectural bottlenecks across stages of the pangenome alignment pipeline.

---

## Model Assumptions

- **Qualitative & Normalized Values**: Values are qualitative/normalized rather than measured hardware characteristics.
- **Literature-Informed Sensitivities**: Bottleneck sensitivities are based on observations from the surveyed literature.
- **Relative Trends**: The model is intended to explore relative trends, not predict absolute performance.
- **Hypothesis-Driven Coefficients**: Coefficients are initial hypotheses and should be replaced with measured data as the model develops.

---

## Key Features

- **Four Modular Pipeline Stages**:
  - **Seeding**: Memory-bound index lookups.
  - **Chaining**: Control-divergent anchor dynamic programming.
  - **Pairwise Extension**: Compute-intensive matrix dynamic programming.
  - **Graph Alignment**: Communication-intensive topological graph traversal (POA).
- **Interactive Hardware & Workload Controls**: Sliders for memory bandwidth, compute throughput, communication bandwidth/latency, PE count, cache factor, frontier width, load imbalance, branch divergence, and graph branching factor.
- **Architecture Presets**: Quick-select profiles for **CPU**, **GPU**, **PIM (Processing-In-Memory)**, **Massively Parallel MIMD (PEZY/Tenstorrent)**, and **Future Adaptive Architecture**.
- **Automated Bottleneck Identification**: Automatically identifies and highlights the dominant bottleneck stage.
- **Sensitivity Experiments**: One-click experiment triggers (*Double Memory Bandwidth*, *Double Compute*, *Double Communication*, *Infinite Compute*, *Infinite Memory*) to test bottleneck shifts.

---

## How to Run

### 1. Prerequisites
Ensure Python 3.9 or higher is installed.

### 2. Install Dependencies
Install the required packages using `pip`:

```bash
pip install -r requirements.txt
```

### 3. Launch the Simulator
Run the Streamlit application:

```bash
streamlit run app.py
```

The application will launch in your default browser at `http://localhost:8501`.

---

## Project Structure

```
Simulator/
├── app.py           # Streamlit user interface and interactive application logic
├── model.py         # Modular pipeline stage, hardware, and workload cost models
├── defaults.py      # Abstract stage coefficients and architecture preset profiles
├── plots.py         # Matplotlib runtime breakdown visualization functions
└── requirements.txt # Python package dependencies (streamlit, pandas, matplotlib)
```
