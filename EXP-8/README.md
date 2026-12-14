
# EXP-8: Mixed Precision Training and Performance Analysis

## 1. Aim

To implement and analyze deep learning model training using standard FP32 precision and Automatic Mixed Precision (AMP), and compare their performance in terms of training time, GPU memory consumption, and test accuracy across different batch sizes.

## 2. Hardware and Software Requirements

### Hardware Configuration

| Component | Specification |
|---|---|
| GPU | NVIDIA GeForce RTX 5060 Ti |
| GPU Memory | 15.9 GB |
| Compute Capability | 12.0 |
| Tensor Cores | Supported |

### Software Configuration

| Component | Specification |
|---|---|
| Programming Language | Python |
| Deep Learning Framework | PyTorch 2.15.0+cu132 |
| CUDA Availability | True |
| GPU Driver | NVIDIA 610.88 |
| Visualization | Matplotlib |

## 3. Introduction

Mixed Precision Training is a technique used to improve deep learning performance by using different numerical precisions during model training.

Traditional FP32 training uses 32-bit floating-point values for computations.

Automatic Mixed Precision (AMP) uses lower-precision operations where appropriate while retaining FP32 precision for operations that require greater numerical stability.

This experiment compares FP32 and AMP training to understand their impact on GPU performance and memory utilization.

## 4. Objectives

- Verify GPU and CUDA availability.
- Implement standard FP32 model training.
- Implement Automatic Mixed Precision training.
- Understand the use of torch.autocast and GradScaler.
- Analyze the effect of different batch sizes.
- Measure training execution time.
- Measure peak GPU memory consumption.
- Compare model test accuracy.
- Generate performance comparison charts.

## 5. Implementation Methodology

The experiment follows these steps:

1. GPU and CUDA verification.
2. PyTorch environment verification.
3. CNN model and dataset initialization.
4. FP32 baseline model training.
5. Automatic Mixed Precision implementation.
6. AMP model training.
7. Batch-size performance testing.
8. Execution time and GPU memory measurement.
9. FP32 and AMP comparison.
10. Performance visualization and analysis.

## 6. Project Files

| Filename | Description |
|---|---|
| `step0_check.py` | Checks PyTorch, CUDA and GPU configuration. |
| `lab_common.py` | Contains shared model, dataset and training functions. |
| `step2_fp32.py` | Executes standard FP32 training. |
| `step3_see_autocast.py` | Demonstrates automatic mixed precision. |
| `step3_amp.py` | Executes AMP training. |
| `step4_batch_sweep.py` | Tests multiple batch sizes in FP32 and AMP modes. |
| `step5_compare.py` | Generates comparison tables and charts. |
| `results.csv` | Stores recorded experimental results. |
| `comparison.png` | Shows the performance comparison graph. |
| `screenshots/` | Contains 11 screenshots of experimental execution. |

## 7. Experimental Configuration

The following batch sizes were evaluated:

`32, 64, 128, 256, 512, 1024, 2048`

Training configuration:

- Number of epochs: 5
- FP32: Standard floating-point precision.
- AMP: Automatic Mixed Precision using FP16 autocasting.
- Optimizer: Adam
- GPU execution: CUDA

## 8. Experimental Results

### 8.1 FP32 vs AMP Comparison

The following table presents the recorded experimental measurements.

| Batch Size | FP32 Time (s) | AMP Time (s) | FP32 Memory (MB) | AMP Memory (MB) | FP32 Accuracy (%) | AMP Accuracy (%) |
|---:|---:|---:|---:|---:|---:|---:|
| 32 | 4.95 | 6.10 | 4891 | 2094 | 76.77 | 76.58 |
| 64 | 5.34 | 4.03 | 1017 | 769 | 73.25 | 71.87 |
| 128 | 5.76 | 3.65 | 1018 | 769 | 64.03 | 65.91 |
| 256 | 5.96 | 3.61 | 1511 | 769 | 62.42 | 64.29 |
| 512 | 6.00 | 3.54 | 4896 | 2100 | 54.42 | 51.75 |
| 1024 | 6.02 | 3.53 | 5264 | 2397 | 67.01 | 66.48 |
| 2048 | 6.03 | 3.50 | 10524 | 4783 | 54.55 | 55.13 |

### 8.2 Key Observations

**Training Time**

- AMP was faster than FP32 for batch sizes 64, 128, 256, 512, 1024 and 2048.
- At batch size 2048, AMP achieved approximately 1.72x speed-up.
- At batch size 32, FP32 was faster than AMP.

**GPU Memory Consumption**

- AMP reduced peak GPU memory consumption across all tested batch sizes.
- At batch size 2048, AMP saved approximately 55% GPU memory compared with FP32.

**Test Accuracy**

- AMP maintained comparable test accuracy to FP32.
- Small variations in accuracy were observed across different batch sizes.
- The accuracy difference depends on the batch size and training execution.

**Batch Size**

- Increasing batch size affects execution time and GPU memory utilization.
- AMP provided better execution time for most tested batch sizes.

## 9. Performance Comparison Graphs

### 9.1 Training Time and GPU Memory Comparison

The following graph compares FP32 and AMP execution time and peak GPU memory consumption for the initial batch-size experiments.

![Initial Performance Comparison](screenshots/07_initial_performance_comparison.png)

### 9.2 Extended Batch-Size Performance Comparison

The extended comparison includes batch sizes from 32 to 2048.

![Extended Performance Comparison](screenshots/10_extended_performance_comparison.png)

### 9.3 Final Comparison Chart

The generated comparison chart is also available as:

![Final Comparison Chart](comparison.png)

## 10. Screenshots and Experimental Evidence

The following screenshots document the actual execution and outputs of the experiment.

### 1. PyTorch and GPU Verification

Verifies the PyTorch version, CUDA availability, GPU name, compute capability and GPU memory.

![GPU and CUDA Verification](screenshots/01_gpu_cuda_verification.png)

### 2. NVIDIA GPU Status

Displays GPU information using the NVIDIA System Management Interface (`nvidia-smi`).

![NVIDIA GPU Status](screenshots/02_nvidia_gpu_status.png)

### 3. FP32 Baseline Training

Shows the execution output of the CNN model using standard FP32 precision.

![FP32 Baseline Training](screenshots/03_fp32_baseline_training.png)

### 4. Common Code Execution

Shows the execution of the shared implementation file.

![Common Code Execution](screenshots/04_common_code_execution.png)

### 5. Automatic Mixed Precision Training

Displays model training results using Automatic Mixed Precision.

![AMP Training](screenshots/05_amp_training.png)

### 6. Initial Batch-Size Sweep

Shows FP32 and AMP training results for batch sizes 32, 64, 128 and 256.

![Initial Batch Sweep](screenshots/06_batch_sweep_32_256.png)

### 7. Initial Performance Comparison

Displays the comparison of execution time and GPU memory for the initial batch-size experiments.

![Initial Comparison](screenshots/07_initial_performance_comparison.png)

### 8. Extended Batch-Size Sweep

Shows the extended FP32 and AMP experiments for batch sizes 512, 1024 and 2048.

![Extended Batch Sweep](screenshots/08_extended_batch_sweep.png)

### 9. Initial Comparison Results

Displays the comparison table, speed-up, memory savings and accuracy differences for the initial batch sizes.

![Initial Comparison Results](screenshots/09_initial_comparison_results.png)

### 10. Extended Performance Comparison

Displays the performance graphs covering batch sizes from 32 to 2048.

![Extended Performance Comparison](screenshots/10_extended_performance_comparison.png)

### 11. Final Comparison Results

Shows the final comparison table and calculated performance improvements for all tested batch sizes.

![Final Comparison Results](screenshots/11_final_comparison_results.png)

## 11. Conclusion

This experiment demonstrates the performance benefits of Automatic Mixed Precision training compared with standard FP32 training.

The recorded results show that AMP can reduce training execution time and GPU memory consumption while maintaining comparable test accuracy.

At batch size 2048:

- FP32 average epoch time: 6.03 seconds.
- AMP average epoch time: 3.50 seconds.
- Speed-up: Approximately 1.72x.
- FP32 peak GPU memory: 10524 MB.
- AMP peak GPU memory: 4783 MB.
- GPU memory savings: Approximately 55%.

Therefore, Automatic Mixed Precision is an effective technique for improving GPU-based deep learning training efficiency.

## 12. Applications

- Deep learning model training.
- GPU performance optimization.
- Efficient neural network computation.
- Large-scale AI model development.
- GPU memory optimization.
- High-performance computing.

## 13. How to Execute

### Step 1: Install Required Packages

```bash
pip install torch torchvision matplotlib
```

### Step 2: Verify GPU and CUDA

```bash
python step0_check.py
```

### Step 3: Execute FP32 Training

```bash
python step2_fp32.py
```

### Step 4: Demonstrate Automatic Mixed Precision

```bash
python step3_see_autocast.py
```

### Step 5: Execute AMP Training

```bash
python step3_amp.py
```

### Step 6: Execute Batch-Size Experiments

```bash
python step4_batch_sweep.py
```

### Step 7: Generate Comparison Results

```bash
python step5_compare.py
```

## 14. Repository Information

**Repository:** Parallel_GPU_Computing_Lab

**Experiment:** EXP-8 – Mixed Precision Training and Performance Analysis

**Platform:** NVIDIA CUDA GPU

**Framework:** PyTorch

**Language:** Python

---

**Note:** The performance values in the results table are transcribed from the recorded experiment screenshots. Actual values may vary when the scripts are executed again due to GPU workload, warm-up, and execution conditions.
