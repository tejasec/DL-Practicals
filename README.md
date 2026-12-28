# Deep Learning & Neural Architectures — Semester VI Practicals

[![Course Code](https://img.shields.io/badge/Course-26%20UBAI%20601-blue)](#course-overview)
[![Credits](https://img.shields.io/badge/Credits-4-informational)](#course-overview)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](#getting-started)
[![Git LFS](https://img.shields.io/badge/Git%20LFS-Enabled-orange)](#git-lfs-and-repo-notes)

Repository for the **Semester VI Deep Learning & Neural Architectures (DLNA)** practicals, assignments, reference books, and research papers at **KES’ B K Shroff College of Arts & M H Shroff College of Commerce** (B.Sc. AI — NEP 2020 Scheme).

---

## Course Overview

| Field | Details |
| :--- | :--- |
| **Course Code** | `26 UBAI 601` |
| **Course Title** | Deep Learning & Neural Architectures (DLNA) |
| **Credits** | 4 (4 lectures/week, 60 min each) |
| **Type / Focus** | Major — Employability |
| **Assessment** | External SEE: 50 Marks (2 Hours) · Internal Assessment: 50 Marks |

---

## Unit-to-Practical Progress

| Unit | Title | Practicals | Status |
| :--- | :--- | :--- | :--- |
| **Unit I** | Deep Learning Fundamentals | [Practical 01 — Implement MLP for classification](./practicals/Practical%2001%20-%20Implement%20MLP%20for%20classification/)<br>[Practical 02 — Activation function comparison](./practicals/Practical%2002%20-%20Activation%20function%20comparison/) | Completed<br>Completed |
| **Unit II** | Convolutional Neural Networks (CNN) | [Practical 03 — CNN for image classification](./practicals/Practical%2003%20-%20CNN%20for%20image%20classification/)<br>[Practical 04 — Transfer learning using pretrained models](./practicals/Practical%2004%20-%20Transfer%20learning%20using%20pretrained%20models/) | Pending<br>Pending |
| **Unit III** | Recurrent Neural Networks (RNN) | [Practical 05 — RNN for sequence prediction](./practicals/Practical%2005%20-%20RNN%20for%20sequence%20prediction/)<br>[Practical 06 — LSTM implementation](./practicals/Practical%2006%20-%20LSTM%20implementation/) | Pending<br>Pending |
| **Unit IV** | Advanced Neural Architectures | [Practical 07 — Attention mechanism demo](./practicals/Practical%2007%20-%20Attention%20mechanism%20demo/)<br>[Practical 08 — Transformer model demo](./practicals/Practical%2008%20-%20Transformer%20model%20demo/)<br>[Practical 09 — Autoencoder implementation](./practicals/Practical%2009%20-%20Autoencoder%20implementation/)<br>[Practical 10 — GAN basic implementation](./practicals/Practical%2010%20-%20GAN%20basic%20implementation/) | Pending<br>Pending<br>Pending<br>Pending |
| **Unit V** | Model Optimization & Deployment | [Practical 11 — Hyperparameter tuning](./practicals/Practical%2011%20-%20Hyperparameter%20tuning/)<br>[Practical 12 — Model evaluation experiment](./practicals/Practical%2012%20-%20Model%20evaluation%20experiment/)<br>[Practical 13 — Save and load model](./practicals/Practical%2013%20-%20Save%20and%20load%20model/)<br>[Practical 14 — DL mini project](./practicals/Practical%2014%20-%20DL%20mini%20project/) | Pending<br>Pending<br>Pending<br>Pending |

> **Completed highlights:**
> - **Practical 01:** Multi-Layer Perceptron (MLP) classifier on the Iris dataset (`96.67%` test accuracy), with structured/commented, raw, and Colab notebooks, PDF export, and Word report.
> - **Practical 02:** Visual and numerical comparison of Binary Step, Linear, Sigmoid, Tanh, ReLU, and Softmax activation functions, with structured/commented and raw notebooks, PDF export, starter template, and Word report.

See [practicals/README.md](./practicals/README.md) for the full practical-by-practical index.

---

## Repository Contents (Tracked on GitHub)

```text
DeepL/
├── practicals/                  # Practicals 01–14 (notebooks, PDFs, Word reports, data/, outputs/)
├── Assignments/                 # Problem sets, home tasks, and submissions
├── Reference Books/             # 4 reference textbooks (tracked via Git LFS)
├── research papers/             # Placeholder for deep learning papers
├── data/                        # Local datasets directory (raw/ & processed/ ignored by Git)
├── .github/workflows/           # CI workflow: notebook JSON validity & no stray checkpoints
├── requirements.txt             # Python dependencies for DLNA practicals
├── .gitattributes               # Git LFS rules & line-ending normalization
├── .gitignore                   # Ignores caches, datasets, swap files, and local-only folders
└── README.md
```

> Local-only study folders (`notes/`, `exam-prep/`, `prerequisites/`, `scripts/`), the standalone syllabus file, raw datasets, virtual environments, `.ipynb_checkpoints/`, and editor swap files are excluded via [`.gitignore`](./.gitignore) and are **not** pushed to GitHub.

---

## Getting Started

### 1. Clone (with Git LFS)
```bash
git lfs install
git clone <your-repo-url>
cd DeepL
git lfs pull
```

### 2. Set Up a Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows (PowerShell)

pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Launch Jupyter Lab
```bash
jupyter lab
```

---

## Reference Books Inventory

| File | Format | Size |
| :--- | :---: | :---: |
| [Deep Learning (2016).epub](./Reference%20Books/Deep%20Learning%20%282016%29.epub) | EPUB | ~14 MB |
| [Deep+Learning+Ian+Goodfellow.pdf](./Reference%20Books/Deep+Learning+Ian+Goodfellow.pdf) | PDF | ~19 MB |
| [Deep Learning with Python (3rd Edition, 2025).pdf](./Reference%20Books/Deep%20Learning%20with%20Python%20%283rd%20Edition%2C%202025%29.pdf) | PDF | ~9.2 MB |
| [Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (3rd Edition, 2022).pdf](./Reference%20Books/Hands-On%20Machine%20Learning%20with%20Scikit-Learn%2C%20Keras%2C%20and%20TensorFlow%20%283rd%20Edition%2C%202022%29.pdf) | PDF | ~68 MB |

---

## Git LFS and Repo Notes

All large binary files (`*.pdf`, `*.epub`, `*.docx`, `*.zip`, `*.psd`) and model weights (`*.pt`, `*.pth`, `*.ckpt`, `*.h5`, `*.hdf5`, `*.onnx`, `*.safetensors`) are configured for **Git LFS** in [`.gitattributes`](./.gitattributes). Currently **20 files** are stored in Git LFS (4 reference books, 2 practical PDF exports, and 14 `.docx` reports).

> **Important before pushing publicly:** `Reference Books/` contains copyrighted commercial textbooks. Push to a **private** GitHub repository, or untrack/exclude `Reference Books/` before making the repository public.
