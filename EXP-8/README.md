
# Experiment 8 – Mixed Precision Model Training

## 1. Aim

To train a convolutional neural network using standard FP32 precision and Automatic Mixed Precision (AMP), and compare their training time, GPU memory consumption, and test accuracy across different batch sizes.

## 2. Hardware and Software Requirements

| Component | Specification |
|---|---|
| GPU | NVIDIA GeForce RTX 5060 Ti |
| GPU Memory | 15.9 GB |
| Compute Capability | 12.0 |
| PyTorch | 2.15.0+cu132 |
| CUDA Available | True |
| Dataset | CIFAR-10 |
| Programming Language | Python |
| Deep Learning Framework | PyTorch |
| Visualization | Matplotlib |

## 3. Experiment Overview

This experiment investigates how mixed precision training improves deep learning performance.

Two training modes are compared:

- FP32: Standard 32-bit floating-point training.
- AMP: Automatic Mixed Precision training using FP16 and FP32 operations.

The experiment also investigates the effect of batch size on training speed, GPU memory usage, and model accuracy.

## 4. Implementation Steps

1. Verify NVIDIA GPU and CUDA availability.
2. Load the CIFAR-10 dataset.
3. Define a Convolutional Neural Network.
4. Train the model using standard FP32 precision.
5. Enable Automatic Mixed Precision using torch.autocast.
6. Use GradScaler for stable gradient scaling.
7. Test multiple batch sizes: 32, 64, 128, 256, 512, 1024 and 2048.
8. Record training time, test accuracy and peak GPU memory.
9. Generate comparison tables and performance charts.

## 5. Project Files

| File | Description |
|---|---|
| step0_check.py | Checks GPU and CUDA availability |
| lab_common.py | Shared dataset, CNN and training functions |
| step2_fp32.py | Executes FP32 training |
| step3_see_autocast.py | Demonstrates automatic mixed precision |
| step3_amp.py | Executes AMP training |
| step4_batch_sweep.py | Compares different batch sizes |
| step5_compare.py | Generates comparison tables and charts |
| results.csv | Stores experimental results |
| comparison.png | Visual comparison of FP32 and AMP |
| screenshots/ | Contains all 11 experiment screenshots |

## 6. Experimental Results

### FP32 vs AMP Comparison

| Batch Size | FP32 Time (s) | AMP Time (s) | FP32 Memory (MB) | AMP Memory (MB) | FP32 Accuracy (%) | AMP Accuracy (%) |
|---:|---:|---:|---:|---:|---:|---:|
| 32 | 4.95 | 6.10 | 4891 | 2094 | 76.77 | 76.58 |
| 64 | 5.34 | 4.03 | 1017 | 769 | 73.25 | 71.87 |
| 128 | 5.76 | 3.65 | 1018 | 769 | 64.03 | 65.91 |
| 256 | 5.96 | 3.61 | 1511 | 769 | 62.42 | 64.29 |
| 512 | 6.00 | 3.54 | 4896 | 2100 | 54.42 | 51.75 |
| 1024 | 6.02 | 3.53 | 5264 | 2397 | 67.01 | 66.48 |
| 2048 | 6.03 | 3.50 | 10524 | 4783 | 54.55 | 55.13 |

### Key Observations

- AMP achieved faster training for batch sizes 64 through 2048.
- At batch size 2048, AMP achieved approximately 1.72x speed-up.
- At batch size 2048, AMP reduced peak allocated GPU memory by approximately 55%.
- Accuracy remained comparable, although some variation was observed.
- At batch size 32, AMP was slower than FP32.
- Both FP32 and AMP completed the largest tested batch size of 2048.

## 7. Performance Comparison

### Training Time

AMP reduced training time for most tested batch sizes.

### GPU Memory

AMP reduced GPU memory consumption compared with FP32.

### Model Accuracy

The accuracy values varied across batch sizes. Mixed precision maintained comparable accuracy in the recorded experiments.

### Batch Size

Increasing batch size changes GPU utilization, training time, and memory requirements.

## 8. Screenshots and Experimental Evidence

The following screenshots show the implementation and execution of the experiment.

### 1. PyTorch and GPU Verification

![GPU Verification](screenshots/01_experiment_evidence.png)

### 2. NVIDIA GPU Status

![NVIDIA SMI](screenshots/02_experiment_evidence.png)

### 3. FP32 Baseline Training

![FP32 Training](screenshots/03_experiment_evidence.png)

### 4. Common Code Execution

![Common Code](screenshots/04_experiment_evidence.png)

### 5. AMP Training

![AMP Training](screenshots/05_experiment_evidence.png)

### 6. Batch Size Sweep – 32 to 256

![Batch Sweep](screenshots/06_experiment_evidence.png)

### 7. Initial Comparison Chart

![Initial Chart](screenshots/07_experiment_evidence.png)

### 8. Extended Batch Size Sweep

![Extended Batch Sweep](screenshots/08_experiment_evidence.png)

### 9. Initial Comparison Results

![Comparison Results](screenshots/09_experiment_evidence.png)

### 10. Extended Comparison Chart

![Extended Chart](screenshots/10_experiment_evidence.png)

### 11. Final Comparison Results

![Final Results](screenshots/11_experiment_evidence.png)

## 9. Conclusion

The experiment demonstrates that Automatic Mixed Precision can improve deep learning training performance by reducing execution time and GPU memory consumption.

At batch size 2048, AMP achieved approximately 1.72x speed-up and 55% lower peak allocated GPU memory compared with FP32.

The results demonstrate the importance of mixed precision and batch-size tuning for efficient GPU-based deep learning.

## 10. Applications

- Deep learning model training
- GPU performance optimization
- Large-scale neural network training
- Cloud GPU cost reduction
- Efficient AI model development

## 11. How to Execute

Install the required packages:

```bash
pip install torch torchvision matplotlib
```

Execute the scripts in order:

```bash
python step0_check.py
python lab_common.py
python step2_fp32.py
python step3_see_autocast.py
python step3_amp.py
python step4_batch_sweep.py
python step5_compare.py
```

Note: The recorded results in this repository are transcribed from the experiment screenshots. New executions may produce different measurements.
