"""Normalize Colab-exported notebooks to standard Jupyter format and apply a dark Matplotlib theme."""

import base64
import contextlib
import functools
import io
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


DARK_RCPARAMS = {
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#161b22",
    "axes.edgecolor": "#30363d",
    "axes.linewidth": 1.0,
    "axes.labelcolor": "#e6edf3",
    "axes.titlecolor": "#f0f6fc",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#21262d",
    "grid.linestyle": "--",
    "grid.linewidth": 0.8,
    "text.color": "#e6edf3",
    "xtick.color": "#8b949e",
    "ytick.color": "#8b949e",
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.titlepad": 10,
    "axes.labelsize": 11,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "lines.linewidth": 2.2,
    "axes.prop_cycle": plt.cycler(
        color=["#58a6ff", "#f78166", "#3fb950", "#d2a8ff", "#ffa657", "#79c0ff"]
    ),
    "legend.frameon": True,
    "legend.facecolor": "#161b22",
    "legend.edgecolor": "#30363d",
    "legend.labelcolor": "#e6edf3",
    "legend.fontsize": 9.5,
    "figure.dpi": 130,
    "savefig.dpi": 130,
    "savefig.facecolor": "#0d1117",
}


def _remap_dark_color(val):
    if isinstance(val, str) and val.lower() in ("black", "k", "#000", "#000000"):
        return "#f0f6fc"
    return val


def _wrap_plotting_for_dark_mode():
    """Ensure hardcoded 'black'/'k' colors remain clearly visible on dark backgrounds."""
    funcs = ("plot", "scatter", "axhline", "axvline", "text", "annotate", "bar", "barh")
    originals = {name: getattr(plt, name) for name in funcs if hasattr(plt, name)}

    for name, orig in originals.items():
        @functools.wraps(orig)
        def wrapper(*args, _orig=orig, **kwargs):
            for key in ("color", "c", "edgecolor", "ec", "facecolor", "fc"):
                if key in kwargs:
                    kwargs[key] = _remap_dark_color(kwargs[key])
            return _orig(*args, **kwargs)

        setattr(plt, name, wrapper)
    return originals


def _restore_plotting(originals):
    for name, orig in originals.items():
        setattr(plt, name, orig)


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
        if cell.get("cell_type") == "markdown" and meta.get("id") == "view-in-github":
            continue

        cell["metadata"] = {
            k: v for k, v in meta.items()
            if k not in ("colab", "colab_type", "id", "outputId")
        }
        cleaned_cells.append(cell)

    nb["cells"] = cleaned_cells
    return nb


def execute_and_retheme(nb: dict, nb_path: Path) -> dict:
    """Re-execute code cells under the unified dark Matplotlib theme."""
    plt.rcdefaults()
    plt.rcParams.update(DARK_RCPARAMS)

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
        originals = _wrap_plotting_for_dark_mode()
        plt.show = custom_show
        try:
            with contextlib.redirect_stdout(stdout_buf):
                exec(compile(src, str(nb_path), "exec"), env)
        finally:
            plt.show = orig_show
            _restore_plotting(originals)
            plt.close("all")

        plt.rcParams.update(DARK_RCPARAMS)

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

        print(f"Dark-rethemed & normalized: {nb_path.relative_to(root)}")


if __name__ == "__main__":
    main()
