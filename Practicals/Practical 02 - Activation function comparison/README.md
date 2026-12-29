# Practical 02: Activation function comparison

**Subject:** Deep Learning & Neural Architectures (DLNA) — 26 UBAI 601  
**Status:** Completed

---

## Aim
Compare the behavior, saturation properties, and output ranges of Binary Step, Linear, Sigmoid, Tanh, ReLU, and Softmax activation functions.

## Prerequisites
- Differential calculus, gradient flow

## Tools & Libraries
- Python 3.10+, Jupyter Notebook
- NumPy, Pandas, Matplotlib

## Step-by-Step Procedure
1. **Environment Setup:** Ensure virtual environment dependencies are installed.
2. **Implementation:** Open either executed notebook below to review or rerun the experiment.
3. **Execution & Evaluation:** Generated input grids and computed values are saved in `data/`; summary JSON and plots in `outputs/`.

## Files Included

### Notebooks
| File | Description |
| :--- | :--- |
| [Practical 2 - Activation Functions Comparison (Structured & Fully Commented).ipynb](./Practical%202%20-%20Activation%20Functions%20Comparison%20%28Structured%20%26%20Fully%20Commented%29.ipynb) | Final executed notebook with sections, comments, plots, and outputs |
| [Practical 2 - Activation Functions Comparison.ipynb](./Practical%202%20-%20Activation%20Functions%20Comparison.ipynb) | Original executed notebook |

### Generated Data (`data/`)
| File | Description |
| :--- | :--- |
| [input_range.csv](./data/input_range.csv) | 400 evenly spaced input values from `-10` to `10` |
| [activation_values.csv](./data/activation_values.csv) | Computed outputs for Binary Step, Linear, Sigmoid, Tanh, and ReLU across all 400 points |
| [softmax_sample_scores.csv](./data/softmax_sample_scores.csv) | Sample logits (`[2, 1, 0.1]`) and resulting Softmax probabilities (`sum = 1.0`) |

### Generated Outputs (`outputs/`)
| File | Description |
| :--- | :--- |
| [activation_summary.json](./outputs/activation_summary.json) | Sample input/output evaluations for all 6 activation functions |
| [binary_step.png](./outputs/binary_step.png) | Binary Step activation plot |
| [linear.png](./outputs/linear.png) | Linear (identity) activation plot |
| [sigmoid.png](./outputs/sigmoid.png) | Sigmoid activation plot |
| [tanh.png](./outputs/tanh.png) | Tanh activation plot |
| [relu.png](./outputs/relu.png) | ReLU activation plot |
| [softmax.png](./outputs/softmax.png) | Softmax output probability bar chart |
| [activation_comparison.png](./outputs/activation_comparison.png) | Combined comparison plot of Binary Step, Linear, Sigmoid, Tanh, and ReLU |

## Covered Activation Functions
1. Binary Step
2. Linear (Identity)
3. Sigmoid (Logistic)
4. Hyperbolic Tangent (Tanh)
5. Rectified Linear Unit (ReLU)
6. Softmax
7. Side-by-side comparison plot

## Viva Questions
- [ ] TODO: Explain the fundamental objective and theoretical motivation behind activation function comparison.
- [ ] TODO: Describe the key algorithmic challenges, edge cases, and hyperparameter sensitivities encountered during implementation.
- [ ] TODO: How does this practical integrate into production workflows or advanced academic research?
