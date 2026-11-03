<div align="center">

# 📊 Sorting Algorithms & SJN Scheduling Benchmark

**Insertion sort vs. merge sort on real workloads and Shortest-Job-Next scheduling, with benchmarks, plots and a report.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge) ![Algorithm Analysis](https://img.shields.io/badge/Algorithm%20Analysis-8250df?style=for-the-badge) ![2026](https://img.shields.io/badge/2026-2ea44f?style=for-the-badge)

</div>

---

## 📖 Overview

Implementation and empirical analysis of insertion sort, merge sort and **Shortest-Job-Next (SJN)** scheduling. The program generates task workloads, measures running times across input sizes and orderings, finds the crossover point between the two sorts and shows how much SJN reduces average waiting time.

## ✨ Features

- Hand-written insertion sort, merge sort and merge (no built-in `sort`)
- SJN scheduler compared with FIFO on a 5,000-task CPU workload — about 70 % lower average waiting time (seed 42)
- Benchmarks on random, sorted, reverse and nearly-sorted inputs
- Plots generated with matplotlib, full write-up in `report.pdf`

## 🚀 Getting Started

```bash
pip install matplotlib
python project1.py
```

## 📁 Project Structure

```text
sorting-and-sjn-scheduling/
├── project1.py
└── report.pdf
```

## 🎓 Context

Project 1 — Algorithm Analysis, Fatih Sultan Mehmet Vakıf University, November 2026. The course provided the template and benchmark harness; the TODO sections (sorting, merging, SJN, plots) are my implementation.

---

<div align="center">

Made by **[Yunus Emre Coşkun](https://github.com/yunusemrecskn)** · Computer Engineering @ Fatih Sultan Mehmet Vakıf University

</div>
