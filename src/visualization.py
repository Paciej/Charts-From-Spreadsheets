import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def setup_style(style: str = "whitegrid", palette: str = "muted", dpi: int = 300):
    sns.set_theme(style=style, palette=palette)
    plt.rcParams["figure.dpi"] = dpi

def save_fig(fig: plt.Figure, path: str):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)

def plot_bar(data, filename: str, title: str = None, xlabel: str = None, ylabel: str = None, horizontal: bool = False):
    fig, ax = plt.subplots(figsize=(8,5))
    if hasattr(data, "plot"):
        data.plot(kind="barh" if horizontal else "bar", ax=ax, color=sns.color_palette())
    else:
        ax.bar(range(len(data)), data)
    if title: ax.set_title(title)
    if xlabel: ax.set_xlabel(xlabel)
    if ylabel: ax.set_ylabel(ylabel)
    save_fig(fig, filename)

def plot_pie(series, filename: str, title: str = None, autopct: str = "%1.1f%%"):
    fig, ax = plt.subplots(figsize=(6,6))
    series.plot.pie(autopct=autopct, ax=ax)
    if title: ax.set_title(title)
    ax.set_ylabel("")  # usuwa etykietę y
    save_fig(fig, filename)

def plot_box(df, x: str, y: str, filename: str, title: str = None):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.boxplot(data=df, x=x, y=y, ax=ax)
    if title: ax.set_title(title)
    save_fig(fig, filename)

def plot_heatmap(df, filename: str, annot: bool = False, cmap: str = "viridis"):
    fig, ax = plt.subplots(figsize=(8,6))
    sns.heatmap(df, annot=annot, fmt=".0f", cmap=cmap, ax=ax)
    save_fig(fig, filename)