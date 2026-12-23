"""Normalize Colab-exported notebooks to standard Jupyter format, apply a black/dark theme, and optionally build a black-mode HTML viewer."""

import argparse
import base64
import contextlib
import functools
import html
import io
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

try:
    from pygments import highlight
    from pygments.formatters import HtmlFormatter
    from pygments.lexers import PythonLexer
except ImportError:
    highlight = None


DARK_RCPARAMS = {
    "figure.facecolor": "#000000",
    "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#30363d",
    "axes.linewidth": 1.0,
    "axes.labelcolor": "#e6edf3",
    "axes.titlecolor": "#ffffff",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#21262d",
    "grid.linestyle": "--",
    "grid.linewidth": 0.8,
    "text.color": "#e6edf3",
    "xtick.color": "#9ca3af",
    "ytick.color": "#9ca3af",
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
    "legend.facecolor": "#0d1117",
    "legend.edgecolor": "#30363d",
    "legend.labelcolor": "#e6edf3",
    "legend.fontsize": 9.5,
    "figure.dpi": 130,
    "savefig.dpi": 130,
    "savefig.facecolor": "#000000",
}


def _remap_dark_color(val):
    if isinstance(val, str) and val.lower() in ("black", "k", "#000", "#000000"):
        return "#f0f6fc"
    return val


def _wrap_plotting_for_dark_mode():
    """Ensure hardcoded 'black'/'k' colors remain clearly visible on black backgrounds."""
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
    """Re-execute code cells under the unified black Matplotlib theme."""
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


def _render_markdown_basic(text: str) -> str:
    """Minimal safe markdown-to-HTML renderer for notebook text blocks."""
    lines = text.splitlines()
    out = []
    for line in lines:
        s = line.strip()
        if s.startswith("### "):
            out.append(f"<h3>{html.escape(s[4:])}</h3>")
        elif s.startswith("## "):
            out.append(f"<h2>{html.escape(s[3:])}</h2>")
        elif s.startswith("# "):
            out.append(f"<h1>{html.escape(s[2:])}</h1>")
        elif s:
            escaped = html.escape(s)
            escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
            escaped = re.sub(r"`(.+?)`", r"<code>\1</code>", escaped)
            out.append(f"<p>{escaped}</p>")
    return "\n".join(out) if out else "<p></p>"


BLACK_SITE_CSS = """
:root {
  --bg: #000000;
  --surface: #0b0e14;
  --code-bg: #11161f;
  --text-bg: #090b10;
  --border: #222834;
  --text: #e6edf3;
  --muted: #8b949e;
  --accent: #58a6ff;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  padding: 2rem 1rem 4rem;
  background: var(--bg);
  color: var(--text);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  line-height: 1.6;
}
.container { max-width: 980px; margin: 0 auto; }
header.topbar {
  display: flex; justify-content: space-between; align-items: center;
  padding-bottom: 1rem; margin-bottom: 1.5rem;
  border-bottom: 1px solid var(--border);
}
header.topbar a { color: var(--accent); text-decoration: none; font-weight: 600; }
.cell {
  margin-bottom: 1.25rem;
  border: 1px solid var(--border);
  border-radius: 10px;
  overflow: hidden;
  background: var(--surface);
}
.cell-markdown {
  background: var(--text-bg);
  padding: 0.9rem 1.25rem;
}
.cell-markdown h1, .cell-markdown h2, .cell-markdown h3 {
  margin: 0.25rem 0; color: #ffffff;
}
.cell-markdown p { margin: 0.35rem 0; }
.cell-code-header {
  display: flex; justify-content: space-between;
  padding: 0.35rem 0.9rem;
  background: #06080c;
  border-bottom: 1px solid var(--border);
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.78rem;
  color: var(--muted);
}
.cell-code-body {
  background: var(--code-bg);
  padding: 0.85rem 1rem;
  overflow-x: auto;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.9rem;
}
.cell-code-body pre { margin: 0; background: transparent !important; }
.cell-output {
  background: #000000;
  border-top: 1px solid var(--border);
  padding: 0.85rem 1rem;
}
.cell-output pre.stdout {
  margin: 0 0 0.75rem 0;
  color: #d1d5db;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.86rem;
  white-space: pre-wrap;
}
.cell-output img {
  max-width: 100%;
  height: auto;
  display: block;
  border-radius: 6px;
}
.nb-list { list-style: none; padding: 0; display: grid; gap: 0.75rem; }
.nb-list li a {
  display: block; padding: 1rem 1.25rem;
  background: var(--surface); border: 1px solid var(--border);
  border-radius: 10px; color: var(--text); text-decoration: none;
}
.nb-list li a:hover { border-color: var(--accent); }
"""


def build_black_html_for_notebook(nb: dict, rel_path: Path, out_html: Path):
    pygments_css = ""
    formatter = None
    if highlight is not None:
        formatter = HtmlFormatter(style="github-dark", noclasses=False)
        pygments_css = formatter.get_style_defs(".highlight")

    blocks = []
    for cell in nb.get("cells", []):
        ctype = cell.get("cell_type")
        src = "".join(cell.get("source", []))
        if ctype == "markdown":
            blocks.append(f'<div class="cell cell-markdown">{_render_markdown_basic(src)}</div>')
        elif ctype == "code":
            ec = cell.get("execution_count")
            ec_label = f"In [{ec}]" if ec is not None else "In [ ]"
            if highlight is not None and formatter is not None:
                code_html = highlight(src, PythonLexer(), formatter)
            else:
                code_html = f"<pre><code>{html.escape(src)}</code></pre>"

            out_parts = []
            for out in cell.get("outputs", []):
                otype = out.get("output_type")
                if otype == "stream":
                    txt = "".join(out.get("text", []))
                    out_parts.append(f'<pre class="stdout">{html.escape(txt)}</pre>')
                elif otype in ("display_data", "execute_result"):
                    data = out.get("data", {})
                    if "image/png" in data:
                        b64 = data["image/png"]
                        out_parts.append(f'<img src="data:image/png;base64,{b64}" alt="Plot output"/>')
                    elif "text/plain" in data:
                        txt = "".join(data["text/plain"])
                        out_parts.append(f'<pre class="stdout">{html.escape(txt)}</pre>')

            output_html = f'<div class="cell-output">{"".join(out_parts)}</div>' if out_parts else ""
            blocks.append(
                f'<div class="cell">'
                f'<div class="cell-code-header"><span>{ec_label}</span><span>Python</span></div>'
                f'<div class="cell-code-body">{code_html}</div>'
                f'{output_html}'
                f'</div>'
            )

    depth = len(rel_path.parts) - 1
    back_to_index = ("../" * depth) + "index.html"
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>{html.escape(rel_path.as_posix())} — Dark Notebook Viewer</title>
  <style>{BLACK_SITE_CSS}\n{pygments_css}</style>
</head>
<body>
  <div class="container">
    <header class="topbar">
      <strong>{html.escape(rel_path.as_posix())}</strong>
      <a href="{back_to_index}">← All Notebooks</a>
    </header>
    {"".join(blocks)}
  </div>
</body>
</html>
"""
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(page, encoding="utf-8")


def build_index_html(entries, out_dir: Path):
    items = "\n".join(
        f'<li><a href="{html.escape(href)}"><strong>{html.escape(title)}</strong></a></li>'
        for title, href in entries
    )
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>Optimization Techniques for AI — Black Mode Notebooks</title>
  <style>{BLACK_SITE_CSS}</style>
</head>
<body>
  <div class="container">
    <header class="topbar">
      <strong>Optimization Techniques for AI — Notebooks (Black Theme)</strong>
      <a href="https://github.com/Saisrikar20/optimization-techniques-for-ai">GitHub Repo</a>
    </header>
    <ul class="nb-list">
      {items}
    </ul>
  </div>
</body>
</html>
"""
    (out_dir / "index.html").write_text(page, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--build-site", type=str, default=None, help="Output directory for black-mode HTML pages")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[2]
    notebooks = sorted(
        p for p in root.rglob("*.ipynb")
        if ".ipynb_checkpoints" not in p.parts
    )

    if not notebooks:
        print("No notebooks found.")
        return

    site_dir = Path(args.build_site) if args.build_site else None
    site_entries = []

    for nb_path in notebooks:
        with nb_path.open("r", encoding="utf-8") as f:
            nb = json.load(f)

        nb = strip_colab_metadata(nb)
        nb = execute_and_retheme(nb, nb_path)

        with nb_path.open("w", encoding="utf-8") as f:
            json.dump(nb, f, indent=1, ensure_ascii=False)
            f.write("\n")

        rel = nb_path.relative_to(root)
        print(f"Black-rethemed & normalized: {rel}")

        if site_dir is not None:
            html_rel = rel.with_suffix(".html")
            build_black_html_for_notebook(nb, rel, site_dir / html_rel)
            site_entries.append((rel.as_posix(), html_rel.as_posix()))

    if site_dir is not None:
        site_dir.mkdir(parents=True, exist_ok=True)
        build_index_html(site_entries, site_dir)
        print(f"Built black-mode HTML site at: {site_dir}")


if __name__ == "__main__":
    main()
