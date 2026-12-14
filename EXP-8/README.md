# EXP-8: Mixed Precision Training and Batch Size Optimization Using CUDA

## 1. Aim

To study and compare the performance of **FP32 (Full Precision)** and **AMP (Automatic Mixed Precision)** training using a CUDA-enabled GPU.

The experiment evaluates the effect of different batch sizes on:
- Training execution time
- GPU memory consumption
- Model accuracy
- Overall training performance

## 2. Hardware and Software Requirements

### Hardware

| Component | Specification |
|---|---|
| GPU | NVIDIA GeForce RTX 5060 Ti |
| GPU Memory | 15.9 GB |
| Compute Capability | 12.0 |
| NVIDIA Driver | 610.88 |

### Software

| Software | Version / Details |
|---|---|
| Operating System | Windows |
| Python | Python environment |
| PyTorch | 2.15.0+cu132 |
| CUDA | Available through PyTorch |
| GPU Monitoring | NVIDIA System Management Interface (nvidia-smi) |

## 3. Introduction

Deep learning model training requires significant GPU computation and memory. Floating-point precision and batch size are two important factors that influence training performance.

This experiment studies two precision modes:

**FP32 (Full Precision)**

- Uses 32-bit floating-point values for computations.
- Provides standard numerical precision.
- Can require more GPU memory and computation time.

**AMP (Automatic Mixed Precision)**

- Uses a combination of lower and higher precision operations.
- Uses FP16 where suitable while maintaining numerical stability.
- Can reduce GPU memory usage and improve training speed.

The experiment compares both approaches across multiple batch sizes to understand their performance on the GPU.

## 4. Experimental Methodology

The experiment was performed in the following stages:

1. Verify PyTorch installation and CUDA availability.
2. Identify the NVIDIA GPU and check its available memory.
3. Execute the baseline training using FP32 precision.
4. Execute training using Automatic Mixed Precision (AMP).
5. Test different batch sizes: 32, 64, 128, 256, 512, 1024, and 2048.
6. Record training time, GPU memory consumption, and accuracy.
7. Compare FP32 and AMP performance.
8. Generate performance comparison charts.

Both precision modes were evaluated using the same experiment settings for comparison.

## 5. Experimental Results

### 5.1 FP32 vs AMP Comparison

The following table presents the recorded results for different batch sizes.

| Batch Size | FP32 Time (s) | FP32 Memory (MB) | FP32 Accuracy | AMP Time (s) | AMP Memory (MB) | AMP Accuracy |
|---:|---:|---:|---:|---:|---:|---:|
| 32 | 4.95 | 4891 | 76.77% | 6.10 | 2094 | 76.58% |
| 64 | 5.34 | 1017 | 73.25% | 4.03 | 769 | 71.87% |
| 128 | 5.76 | 1018 | 64.03% | 3.65 | 769 | 65.91% |
| 256 | 5.96 | 1511 | 62.42% | 3.61 | 769 | 64.29% |
| 512 | 6.00 | 4896 | 54.42% | 3.54 | 2100 | 51.75% |
| 1024 | 6.02 | 5264 | 67.01% | 3.53 | 2397 | 66.48% |
| 2048 | 6.03 | 10524 | 54.55% | 3.50 | 4783 | 55.13% |

*Note: These are the recorded experimental results. Execution time and memory usage can vary depending on GPU load and system conditions.*

### 5.2 Initial Performance Comparison (Batch Sizes 32–256)

![Initial performance comparison](screenshots/07_comparison_chart_32_256.png)

### 5.3 Extended Performance Comparison (Batch Sizes 32–2048)

![Extended performance comparison](screenshots/10_comparison_chart_extended.png)

## 6. Performance Analysis

The experimental results show the following observations:

### FP32 Training

- FP32 provides the baseline for comparison.
- Training time generally increased as batch size increased.
- Larger batch sizes resulted in higher GPU memory consumption.

### AMP Training

- AMP reduced GPU memory consumption in the recorded experiments.
- For batch sizes 64 and above, AMP achieved lower execution times than FP32.
- AMP maintained accuracy values close to the FP32 results.

### Batch Size Analysis

- Smaller batch sizes generally require less memory.
- Larger batch sizes can process more samples in each iteration.
- Increasing batch size does not always improve overall training performance.
- The best batch size depends on the GPU, model, memory availability, and training configuration.

### Key Observation

At batch size 2048:

- FP32 execution time: 6.03 seconds.
- AMP execution time: 3.50 seconds.
- FP32 GPU memory: 10524 MB.
- AMP GPU memory: 4783 MB.

AMP achieved approximately **1.72× speedup** and used approximately **54.5% less GPU memory** than FP32 at this batch size.

## 7. Screenshots and Experimental Evidence

### 7.1 GPU and CUDA Verification

![PyTorch GPU check](screenshots/01_pytorch_gpu_check.png)

![NVIDIA GPU status](screenshots/02_nvidia_smi.png)

### 7.2 FP32 Baseline Training

![FP32 training](screenshots/03_fp32_training.png)

### 7.3 Common Code Execution

![Common code execution](screenshots/04_common_code_execution.png)

### 7.4 AMP Training

![AMP training](screenshots/05_amp_training.png)

### 7.5 Initial Batch Size Sweep

![Batch sweep 32 to 256](screenshots/06_batch_sweep_32_256.png)

### 7.6 Initial Comparison Chart

![Initial comparison chart](screenshots/07_comparison_chart_32_256.png)

### 7.7 Extended Batch Size Sweep

![Extended batch sweep](screenshots/08_extended_batch_sweep.png)

### 7.8 Initial Comparison Results

![Initial comparison results](screenshots/09_comparison_results_initial.png)

### 7.9 Extended Comparison Chart

![Extended comparison chart](screenshots/10_comparison_chart_extended.png)

### 7.10 Final Comparison Results

![Final comparison results](screenshots/11_final_comparison_results.png)

## 8. Conclusion

This experiment demonstrates the effect of mixed precision training and batch size selection on GPU performance.

The comparison between FP32 and AMP shows that Automatic Mixed Precision can improve training speed and reduce GPU memory consumption while maintaining comparable accuracy.

The results also demonstrate that selecting an appropriate batch size is important for balancing execution time, memory usage, and model accuracy.

Therefore, AMP is a useful optimization technique for deep learning workloads running on modern CUDA-enabled GPUs.

## 9. Applications

- Deep learning model training
- GPU performance optimization
- Large-batch training
- Memory-efficient neural network training
- Accelerating deep learning workloads using CUDA

## 10. Repository Structure

```text
EXP-8/
│
├── README.md
├── step0_check.py
├── lab_common.py
├── step2_fp32.py
├── step3_see_autocast.py
├── step3_amp.py
├── step4_batch_sweep.py
├── step5_compare.py
├── results.csv
│
└── screenshots/
    ├── 01_pytorch_gpu_check.png
    ├── 02_nvidia_smi.png
    ├── 03_fp32_training.png
    ├── 04_common_code_execution.png
    ├── 05_amp_training.png
    ├── 06_batch_sweep_32_256.png
    ├── 07_comparison_chart_32_256.png
    ├── 08_extended_batch_sweep.png
    ├── 09_comparison_results_initial.png
    ├── 10_comparison_chart_extended.png
    └── 11_final_comparison_results.png
```

*The Python filenames above describe the reconstructed experiment scripts. Ensure those files are present in the repository before publishing this structure.*

---

**Experiment:** EXP-8 – Mixed Precision Training and Batch Size Optimization  
**Course:** Parallel and GPU Computing Lab  
**Repository:** Parallel_GPU_Computing_Lab
