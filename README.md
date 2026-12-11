
# 🧬 GeneWeaver
### GPU-Accelerated CRISPR Alignment Engine

**A Python-based bioinformatics platform for DNA sequence scanning, target matching, and computational off-target exploration.**

<p align="center">

  ![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
  ![Streamlit](https://img.shields.io/badge/Interface-Streamlit-FF4B4B?logo=streamlit)
  ![NumPy](https://img.shields.io/badge/NumPy-Computing-013243?logo=numpy)
  ![Numba](https://img.shields.io/badge/Numba-CUDA-00A98F)
  ![Status](https://img.shields.io/badge/Status-In%20Development-orange)

</p>

---

## 1. Project Overview

GeneWeaver is a computational bioinformatics project that explores DNA sequence matching for CRISPR-related target analysis.

The platform accepts FASTA genome data, validates DNA sequences, scans for target-like sequence regions, calculates mismatch counts, and presents the results through an interactive web interface.

The project combines Python-based sequence processing, CPU alignment, CUDA kernel development, memory-transfer utilities, automated tests, and a Streamlit interface.

> **Current implementation note:** The integrated analysis pipeline currently executes alignment on the CPU. A Numba CUDA alignment kernel and GPU memory-transfer utilities have been developed separately, but GPU execution has not yet been integrated into the main pipeline. Actual CUDA execution requires compatible hardware.

## 2. Key Features

- **FASTA Processing:** Parse DNA sequences from FASTA files.
- **DNA Validation:** Validate input sequences against A, C, G and T.
- **Genome Chunking:** Divide sequences into configurable chunks.
- **Target Matching:** Scan genome sequences using sliding-window comparison.
- **Mismatch Detection:** Identify matches within a configurable mismatch threshold.
- **CUDA Kernel:** Separate Numba CUDA implementation for parallel mismatch calculation.
- **GPU Memory Utilities:** Prepare, transfer and retrieve numerical arrays.
- **Interactive Web Interface:** Upload FASTA files and configure alignment parameters.
- **Data Visualization:** Display match positions and mismatch information.
- **Report Export:** Download analysis results in JSON and CSV formats.
- **Automated Testing:** Validate core processing and alignment functionality.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core development |
| NumPy | Numerical arrays |
| Numba CUDA | GPU kernel development |
| Streamlit | Interactive web application |
| Pandas | Result tables and CSV exports |
| BioPython | Listed dependency; integration into the pipeline is pending |
| Dask | Listed dependency; distributed processing integration is pending |
| Pytest | Automated testing |
| Textual | Terminal dashboard |

## 4. System Architecture

```mermaid
flowchart TD
    A[FASTA Genome Upload] --> B[FASTA Parser]
    B --> C[DNA Validation]
    C --> D[Genome Chunking]
    D --> E[Integrated Analysis Pipeline]
    E --> F[CPU Sliding Window Alignment]
    F --> G[Mismatch Detection]
    G --> H[Match Results]
    H --> I[Streamlit Dashboard]
    I --> J[Visualization and Reports]

    K[Numba CUDA Kernel] -. Separate GPU implementation .-> L[GPU Alignment]
    M[GPU Memory Utilities] -. Separate utilities .-> L
```

## 5. Project Structure

```text
GeneWeaver/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── sample_genome.fasta
│
├── docs/
│
├── benchmarks/
│
├── src/
│   ├── __init__.py
│   ├── alignment.py
│   ├── fasta_parser.py
│   ├── genome_processor.py
│   ├── gpu_alignment.py
│   ├── gpu_check.py
│   ├── gpu_memory.py
│   ├── pipeline.py
│   └── dashboard.py
│
└── tests/
    ├── test_genome_processor.py
    ├── test_gpu_alignment.py
    ├── test_gpu_memory.py
    └── test_pipeline.py
```

## 6. Installation and Setup

### Prerequisites

- Python 3.11
- Git
- pip
- CUDA-compatible NVIDIA GPU and supported CUDA environment for GPU execution

### Clone the repository

```bash
git clone https://github.com/aayuabcd/GeneWeaver-GPU-CRISPR-Alignment-Engine.git

cd GeneWeaver-GPU-CRISPR-Alignment-Engine
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Launch the web application

```bash
python -m streamlit run app.py
```

Open:

```text
http://localhost:8501
```

### Run the integrated pipeline

```bash
python -m src.pipeline
```

### Run automated tests

```bash
python -m pytest -v
```

## 7. Example Analysis

Sample FASTA input:

```text
>sample_genome
ATGCGTACATGAGTACATGCGTTC
```

Example configuration:

| Parameter | Value |
|---|---|
| Target DNA | ATGC |
| Maximum mismatches | 0 |
| Chunk size | 8 |

Expected exact-match positions:

| Position (0-based) | Mismatches |
|---:|---:|
| 0 | 0 |
| 16 | 0 |

These results demonstrate the current sample pipeline, not a validated biological off-target prediction.

## 8. Testing and Validation

The development process includes tests for:

- DNA sequence validation
- Genome chunking
- CPU mismatch calculations
- FASTA parsing
- Integrated pipeline execution
- GPU availability and memory utilities

**Previously recorded test result:** 18 passed, 1 skipped. The skipped test relates to GPU memory transfer when CUDA hardware is unavailable.

Run the test suite again after making changes to verify the current result.

## 9. Development Roadmap

| Phase | Planned work |
|---|---|
| Phase 1 | Project setup, DNA validation and FASTA parsing |
| Phase 2 | CPU alignment and benchmark development |
| Phase 3 | CUDA kernel and GPU memory utilities |
| Phase 4 | Integrated pipeline and interactive dashboard |
| Next | Integrate verified GPU execution into the main pipeline |
| Next | DNA alignment visualization and detailed reports |
| Next | Performance comparison on compatible GPU hardware |
| Next | Documentation, deployment and expanded testing |

## 10. Current Limitations

- The integrated alignment pipeline currently uses CPU execution.
- CUDA kernel execution requires compatible NVIDIA hardware and software.
- GPU performance has not yet been verified against the integrated pipeline.
- Current matching uses positional mismatch counting; it does not implement a complete biological CRISPR off-target prediction model.
- Distributed processing with Dask is not yet integrated.
- BioPython is listed as a dependency but the current FASTA parser uses a custom Python implementation.

## 11. Future Scope

- Integrate GPU acceleration into the main analysis pipeline.
- Develop larger-scale genome processing.
- Add detailed DNA alignment visualizations.
- Improve benchmarking across CPU and GPU hardware.
- Add richer sequence analysis and reporting.
- Explore scalable bioinformatics workflows.

## 12. Project Information

**Project:** GeneWeaver – GPU-Accelerated CRISPR Alignment Engine  
**Organization:** Infotact Solutions  
**Domain:** Python Development | Bioinformatics | GPU Computing  
**Repository:** https://github.com/aayuabcd/GeneWeaver-GPU-CRISPR-Alignment-Engine

---

*GeneWeaver is a software development and computational research prototype. Its outputs are not clinical or experimental CRISPR guidance.*
