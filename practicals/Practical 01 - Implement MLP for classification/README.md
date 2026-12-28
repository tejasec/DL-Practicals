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
- PyTorch / TensorFlow, NumPy, Matplotlib, Scikit-Learn

## Step-by-Step Procedure
1. **Environment Setup:** Ensure virtual environment dependencies are installed; verify input data in `data/`.
2. **Implementation:** Open the executed Iris MLP notebook(s) below to review or rerun the experiment.
3. **Execution & Evaluation:** Execute experiments, validate performance metrics, and record outputs in `outputs/`.
4. **Documentation:** Compile observations, graphs, and conclusions into `Practical 01 - Report.docx`.

## Files Included
| File | Description |
| :--- | :--- |
| [Practical 1 - Implement MLP for classification using the Iris Dataset (Structured & Fully Commented).ipynb](./Practical%201%20-%20Implement%20MLP%20for%20classification%20using%20the%20Iris%20Dataset%20%28Structured%20%26%20Fully%20Commented%29.ipynb) | Final executed notebook with sections, comments, and outputs (**96.67% test accuracy**) |
| [Practical 1 - Implement MLP for classification using the Iris Dataset.ipynb](./Practical%201%20-%20Implement%20MLP%20for%20classification%20using%20the%20Iris%20Dataset.ipynb) | Original executed notebook |
| [Iris_MLP_Classification.ipynb](./Iris_MLP_Classification.ipynb) | Colab-origin notebook (unexecuted) |
| [Practical 1 - Implement MLP for classification using the Iris Dataset.pdf](./Practical%201%20-%20Implement%20MLP%20for%20classification%20using%20the%20Iris%20Dataset.pdf) | PDF export |
| [Practical 01 - Report.docx](./Practical%2001%20-%20Report.docx) | Laboratory report |

## Summary of Recorded Results
- **Dataset:** Iris (`train_test_split`, `test_size=0.2`, stratified, `StandardScaler` fit on training split)
- **Model:** `sklearn.neural_network.MLPClassifier(hidden_layer_sizes=(10,), activation='relu', solver='adam', max_iter=1000, random_state=42)`
- **Test Accuracy:** `96.67%` (macro precision/recall/F1: `0.97` / `0.97` / `0.97` — setosa `1.00`, versicolor `0.95`, virginica `0.95`)

## Expected Output
- Verified execution results, generated plots, and logged evaluation metrics stored in `outputs/`.
- Documented findings in the laboratory report.

## Viva Questions
- [ ] TODO: Explain the fundamental objective and theoretical motivation behind implement mlp for classification.
- [ ] TODO: Describe the key algorithmic challenges, edge cases, and hyperparameter sensitivities encountered during implementation.
- [ ] TODO: How does this practical integrate into production workflows or advanced academic research?
