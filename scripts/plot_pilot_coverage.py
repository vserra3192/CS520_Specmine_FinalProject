"""Plot the local evidence available for the saved pilot."""

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator


ROOT = Path(__file__).resolve().parents[1]


def main(inventory, out):
    pilot = json.loads(inventory.read_bytes())["pilot"]
    n = pilot["candidates"]
    metrics = {
        "At least one spec-file commit": "with_local_spec_history",
        "Any indexed PR in the repository": "with_pr_layer_for_repo",
        "Exact spec path in a merged PR with code": "with_merged_code_and_exact_path_pr",
        "A typed PR reference in the spec index": "with_typed_pr_reference",
        "Two or more commits on the spec path": "with_multiple_local_spec_commits",
    }
    values = [pilot[key] for key in metrics.values()]
    fig, ax = plt.subplots(figsize=(9.4, 4.05))
    fig.subplots_adjust(left=0.39, right=0.94, top=0.83, bottom=0.28)
    ax.barh(list(metrics), values, height=0.53, color="#37647a")
    ax.invert_yaxis()
    ax.set_xlim(0, n + 1.35)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=5))
    ax.set_xlabel("Number of candidate specifications", labelpad=7)
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#d7dfe2", linewidth=0.8)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0, pad=8)
    for row, value in enumerate(values):
        ax.text(value + 0.28, row, str(value), va="center", fontweight="bold")
    fig.text(0.025, 0.92, f"Local history available for the saved pilot (n = {n})",
             fontsize=15, fontweight="bold")
    fig.text(0.025, 0.055, "A candidate can appear in several bars. Exact path matches and typed "
             "references identify PRs to inspect.\nCounts from the SpecMine v1.1 sample and the saved pilot manifest.",
             fontsize=9, color="#35454d", linespacing=1.4)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, default=ROOT / "results/pilot_audit/inventory.json")
    parser.add_argument("--out", type=Path, default=ROOT / "figures/pilot_history_coverage.png")
    args = parser.parse_args()
    main(args.inventory, args.out)
