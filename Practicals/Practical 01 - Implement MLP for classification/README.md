# Practical 01: Implement MLP for classification

**Subject:** Deep Learning & Neural Architectures (DLNA) — 26 UBAI 601  
**Status:** Completed

---

## Aim
Implement a Multi-Layer Perceptron (MLP) for multi-class classification using backpropagation and evaluate its convergence.

## Prerequisites
- Basic Python, Linear Algebra, Perceptron concept

## Tools & Libraries
- Python 3.10+, Jupyter Notebook
- NumPy, Pandas, Matplotlib, Scikit-Learn

## Step-by-Step Procedure
1. **Environment Setup:** Ensure virtual environment dependencies are installed.
2. **Implementation:** Open either executed Iris MLP notebook below to review or rerun the experiment.
3. **Execution & Evaluation:** Generated dataset splits are saved in `data/` and evaluation artifacts/plots in `outputs/`.

## Files Included

### Notebooks
| File | Description |
| :--- | :--- |
| [Practical 1 - Implement MLP for classification using the Iris Dataset (Structured & Fully Commented).ipynb](./Practical%201%20-%20Implement%20MLP%20for%20classification%20using%20the%20Iris%20Dataset%20%28Structured%20%26%20Fully%20Commented%29.ipynb) | Final executed notebook with sections, comments, and outputs (**96.67% test accuracy**) |
| [Practical 1 - Implement MLP for classification using the Iris Dataset.ipynb](./Practical%201%20-%20Implement%20MLP%20for%20classification%20using%20the%20Iris%20Dataset.ipynb) | Original executed notebook |

### Generated Data (`data/`)
| File | Description |
| :--- | :--- |
| [iris.csv](./data/iris.csv) | Full Iris dataset (150 rows, 4 features + target/species) |
| [iris_train.csv](./data/iris_train.csv) | Stratified training split (120 rows, `random_state=42`) |
| [iris_test.csv](./data/iris_test.csv) | Stratified test split (30 rows, `random_state=42`) |

### Generated Outputs (`outputs/`)
| File | Description |
| :--- | :--- |
| [metrics.json](./outputs/metrics.json) | Model hyperparameters, accuracy, confusion matrix, classification report, and sample prediction |
| [evaluation_summary.txt](./outputs/evaluation_summary.txt) | Human-readable run summary and classification report |
| [predictions.csv](./outputs/predictions.csv) | Test-set predictions and class probabilities (30 rows) |
| [loss_curve.png](./outputs/loss_curve.png) | Training loss curve (`948` iterations) |
| [confusion_matrix.png](./outputs/confusion_matrix.png) | Labeled test-set confusion matrix |

## Summary of Recorded Results
- **Dataset:** Iris (`train_test_split`, `test_size=0.2`, stratified, `StandardScaler` fit on training split)
- **Model:** `sklearn.neural_network.MLPClassifier(hidden_layer_sizes=(10,), activation='relu', solver='adam', max_iter=1000, random_state=42)`
- **Iterations:** `948`
- **Test Accuracy:** `96.67%` (macro precision/recall/F1: `0.97` / `0.97` / `0.97` — setosa `1.00`, versicolor `0.95`, virginica `0.95`)
- **Sample Prediction:** `[5.1, 3.5, 1.4, 0.2]` → `setosa`

## Viva Questions
- [ ] TODO: Explain the fundamental objective and theoretical motivation behind implementing an MLP for classification.
- [ ] TODO: Describe the key algorithmic challenges, edge cases, and hyperparameter sensitivities encountered during implementation.
- [ ] TODO: How does this practical integrate into production workflows or advanced academic research?
