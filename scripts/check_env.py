"""Verify Python packages and compute devices for DLNA practicals."""

import importlib
import sys

CORE_PACKAGES = [
    ("numpy", "NumPy"),
    ("pandas", "Pandas"),
    ("scipy", "SciPy"),
    ("matplotlib", "Matplotlib"),
    ("seaborn", "Seaborn"),
    ("PIL", "Pillow"),
    ("sklearn", "Scikit-learn"),
    ("tqdm", "tqdm"),
    ("jupyterlab", "JupyterLab"),
]

DL_PACKAGES = [
    ("torch", "PyTorch"),
    ("torchvision", "torchvision"),
    ("tensorflow", "TensorFlow (optional)"),
]


def check_module(module_name: str, label: str, required: bool = True) -> bool:
    try:
        mod = importlib.import_module(module_name)
        version = getattr(mod, "__version__", "installed")
        print(f"  [OK]   {label:<24} {version}")
        return True
    except ImportError:
        tag = "MISS" if required else "SKIP"
        print(f"  [{tag}] {label:<24} not installed")
        return not required


def main() -> int:
    print(f"Python: {sys.version.split()[0]} ({sys.executable})\n")

    print("Core packages:")
    core_ok = all([check_module(m, lbl, required=True) for m, lbl in CORE_PACKAGES])

    print("\nDeep learning frameworks:")
    for m, lbl in DL_PACKAGES:
        check_module(m, lbl, required=False)

    print("\nHardware acceleration:")
    try:
        import torch

        if torch.cuda.is_available():
            print(f"  [OK]   CUDA GPU                 {torch.cuda.get_device_name(0)}")
        elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            print("  [OK]   Apple MPS                available")
        else:
            print("  [INFO] Compute device           CPU only")
    except ImportError:
        print("  [SKIP] PyTorch not installed; cannot probe GPU/MPS.")

    print()
    if core_ok:
        print("Environment check passed for core DLNA packages.")
        return 0
    print("Some required core packages are missing. Run: pip install -r requirements.txt")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
