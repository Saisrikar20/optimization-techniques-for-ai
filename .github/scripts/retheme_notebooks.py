"""Normalize Colab-exported notebooks to standard Jupyter format and re-theme plots."""

import base64
import contextlib
import io
import json
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


JUPYTER_RCPARAMS = {
    "figure.facecolor": "#f1f5f9",
    "axes.facecolor": "#ffffff",
    "axes.edgecolor": "#cbd5e1",
    "axes.linewidth": 1.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#e2e8f0",
    "grid.linestyle": "--",
    "grid.linewidth": 0.8,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.titlepad": 10,
    "axes.labelsize": 11,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "lines.linewidth": 2.0,
    "legend.frameon": True,
    "legend.facecolor": "#ffffff",
    "legend.edgecolor": "#cbd5e1",
    "legend.fontsize": 9.5,
    "figure.dpi": 130,
    "savefig.dpi": 130,
    "savefig.facecolor": "#f1f5f9",
}


def strip_colab_metadata(nb: dict) -> dict:
    """Convert Colab-specific notebook and cell metadata into clean standard Jupyter format."""
    nb["nbformat"] = 4
    nb["nbformat_minor"] = 5

    nb["metadata"] = {
        "kernelspec": {
            "display_name": "Python 3 (ipykernel)",
            "language": "python",
            "name": "python3",
        },
        "language_info": {
            "codemirror_mode": {"name": "ipython", "version": 3},
            "file_extension": ".py",
            "mimetype": "text/x-python",
            "name": "python",
            "nbconvert_exporter": "python",
            "pygments_lexer": "ipython3",
        },
    }

    cleaned_cells = []
    for cell in nb.get("cells", []):
        meta = cell.get("metadata", {})
        # Remove auto-generated Colab 'Open in Colab' header badge cell
        if cell.get("cell_type") == "markdown" and meta.get("id") == "view-in-github":
            continue

        # Strip Colab-specific metadata keys
        new_meta = {
            k: v for k, v in meta.items()
            if k not in ("colab", "colab_type", "id", "outputId")
        }
        cell["metadata"] = new_meta
        cleaned_cells.append(cell)

    nb["cells"] = cleaned_cells
    return nb


def execute_and_retheme(nb: dict, nb_path: Path) -> dict:
    """Re-execute code cells under the unified Jupyter Matplotlib theme."""
    plt.rcdefaults()
    plt.rcParams.update(JUPYTER_RCPARAMS)

    env = {}
    exec_count = 0

    for cell in nb.get("cells", []):
        if cell.get("cell_type") != "code":
            continue

        exec_count += 1
        cell["execution_count"] = exec_count
        src = "".join(cell.get("source", []))

        captured_images = []
        stdout_buf = io.StringIO()

        def custom_show(*args, **kwargs):
            for fig_num in plt.get_fignums():
                fig = plt.figure(fig_num)
                img_buf = io.BytesIO()
                fig.savefig(img_buf, format="png", bbox_inches="tight", facecolor=fig.get_facecolor())
                img_buf.seek(0)
                captured_images.append(base64.b64encode(img_buf.read()).decode("ascii"))
            plt.close("all")

        orig_show = plt.show
        plt.show = custom_show
        try:
            with contextlib.redirect_stdout(stdout_buf):
                exec(compile(src, str(nb_path), "exec"), env)
        finally:
            plt.show = orig_show
            plt.close("all")

        # Keep user's plot styling consistent even if they re-import plt
        plt.rcParams.update(JUPYTER_RCPARAMS)

        outputs = []
        out_text = stdout_buf.getvalue()
        if out_text:
            outputs.append({
                "output_type": "stream",
                "name": "stdout",
                "text": out_text.splitlines(keepends=True),
            })
        for b64 in captured_images:
            outputs.append({
                "output_type": "display_data",
                "data": {
                    "text/plain": ["<Figure>"],
                    "image/png": b64,
                },
                "metadata": {},
            })
        cell["outputs"] = outputs

    return nb


def main():
    root = Path(__file__).resolve().parents[2]
    notebooks = sorted(
        p for p in root.rglob("*.ipynb")
        if ".ipynb_checkpoints" not in p.parts
    )

    if not notebooks:
        print("No notebooks found.")
        return

    for nb_path in notebooks:
        with nb_path.open("r", encoding="utf-8") as f:
            nb = json.load(f)

        nb = strip_colab_metadata(nb)
        nb = execute_and_retheme(nb, nb_path)

        with nb_path.open("w", encoding="utf-8") as f:
            json.dump(nb, f, indent=1, ensure_ascii=False)
            f.write("\n")

        print(f"Rethemed & normalized: {nb_path.relative_to(root)}")


if __name__ == "__main__":
    main()
