
import csv

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt


# Read results

rows = {}

with open("results.csv") as f:

    for r in csv.DictReader(f):

        rows[
            (r["mode"], int(r["batch_size"]))
        ] = r


batch_sizes = sorted({
    bs for (_, bs) in rows
})


def num(r, key):

    try:
        return float(r[key])

    except (ValueError, TypeError, KeyError):
        return None


def get(mode, bs, key):

    r = rows.get((mode, bs))

    return num(r, key) if r else None


# Print comparison table

print(
    f"{'Batch':>6} | {'Mode':>5} | "
    f"{'Epoch time (s)':>14} | "
    f"{'Peak mem (MB)':>13} | "
    f"{'Test acc (%)':>12}"
)

print("-" * 64)


for bs in batch_sizes:

    for mode in ("FP32", "AMP"):

        r = rows.get((mode, bs))

        if r:

            print(
                f"{bs:>6} | {mode:>5} | "
                f"{r['avg_epoch_s']:>14} | "
                f"{r['peak_mem_mb']:>13} | "
                f"{r['final_acc']:>12}"
            )


# Calculate performance differences

print("\nAMP compared with FP32:")

for bs in batch_sizes:

    t32 = get("FP32", bs, "avg_epoch_s")
    t16 = get("AMP", bs, "avg_epoch_s")

    m32 = get("FP32", bs, "peak_mem_mb")
    m16 = get("AMP", bs, "peak_mem_mb")

    a32 = get("FP32", bs, "final_acc")
    a16 = get("AMP", bs, "final_acc")

    if all(
        v is not None and v > 0
        for v in (t32, t16, m32, m16, a32, a16)
    ):

        print(
            f"batch {bs:>4}: "
            f"speed-up {t32 / t16:.2f}x, "
            f"memory saved "
            f"{100 * (1 - m16 / m32):.0f}%, "
            f"accuracy difference "
            f"{a16 - a32:+.2f} points"
        )


# Find largest tested batch size

print()

for mode in ("FP32", "AMP"):

    ok = [
        bs for bs in batch_sizes
        if (get(mode, bs, "avg_epoch_s") or 0) > 0
    ]

    print(
        f"Largest tested batch size that fits ({mode}):",
        max(ok) if ok else "none"
    )


# Generate comparison chart

valid_batches = [
    bs for bs in batch_sizes
    if all(
        get(mode, bs, "avg_epoch_s") is not None
        and get(mode, bs, "peak_mem_mb") is not None
        for mode in ("FP32", "AMP")
    )
]

fig, axes = plt.subplots(
    1,
    2,
    figsize=(11, 4.5)
)

w = 0.38

for ax, key, title in (
    (
        axes[0],
        "avg_epoch_s",
        "Time per epoch (s)"
    ),
    (
        axes[1],
        "peak_mem_mb",
        "Peak GPU memory (MB)"
    )
):

    for k, mode in enumerate(("FP32", "AMP")):

        vals = [
            get(mode, bs, key)
            for bs in valid_batches
        ]

        ax.bar(
            [
                i + k * w
                for i in range(len(valid_batches))
            ],
            vals,
            w,
            label=mode
        )

    ax.set_xticks([
        i + w / 2
        for i in range(len(valid_batches))
    ])

    ax.set_xticklabels(valid_batches)

    ax.set_xlabel("Batch size")

    ax.set_title(title)

    ax.legend()


plt.tight_layout()

plt.savefig(
    "comparison.png",
    dpi=150
)

print("\nSaved chart: comparison.png")
