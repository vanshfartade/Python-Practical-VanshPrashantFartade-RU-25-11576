# Name: Vansh Prashant Fartade
# Roll Number: RU-25-11576
# Unit: 5
# Question Number: 5.2

from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import pandas as pd

FOLDER = Path(__file__).resolve().parent
SUBJECTS = ["Python", "Maths", "English", "Physics", "Statistics"]
COLORS = ["#13665f", "#399e93", "#4267a7", "#e8a445", "#cc5963"]
INK = "#172f43"


def student_data():
    marks = [
        [95, 88, 92, 87, 90], [73, 65, 76, 60, 68], [43, 40, 56, 42, 48],
        [86, 79, 84, 77, 81], [62, 49, 65, 51, 53], [36, 25, 40, 33, 34],
        [78, 74, 81, 71, 76], [93, 91, 85, 84, 82], [75, 61, 72, 59, 58],
        [84, 71, 79, 77, 74], [58, 52, 63, 49, 58], [68, 59, 74, 55, 54],
        [91, 82, 93, 88, 86], [34, 34, 49, 28, 40], [85, 78, 73, 68, 71],
        [82, 62, 71, 69, 61], [66, 58, 63, 55, 58], [49, 43, 62, 40, 46],
        [99, 94, 88, 90, 99], [76, 69, 81, 67, 72], [83, 72, 79, 65, 66],
        [48, 31, 43, 32, 36], [77, 68, 78, 63, 69], [53, 45, 67, 48, 52],
        [87, 84, 78, 69, 77],
    ]
    data = pd.DataFrame(marks, columns=SUBJECTS, index=range(1, len(marks) + 1))
    data.index.name = "Student_ID"
    data["Total"] = data[SUBJECTS].sum(axis=1)
    data["Percentage"] = data["Total"] / len(SUBJECTS)
    data["Grade"] = pd.cut(data["Percentage"], [0, 40, 60, 70, 80, 101],
                           labels=list("FDCBA"), right=False)
    return data


def chart(title, subtitle):
    fig, ax = plt.subplots(figsize=(9, 5.5))
    fig.subplots_adjust(top=0.77, bottom=0.15, left=0.11, right=0.95)
    fig.text(0.085, 0.89, title, fontsize=20, weight="bold", color=INK)
    fig.text(0.085, 0.83, subtitle, fontsize=11, color="#476378")
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=8, colors=INK)
    ax.set_axisbelow(True)
    return fig, ax


def save(fig, name):
    fig.savefig(FOLDER / name, dpi=300, facecolor="white")
    plt.close(fig)


def main():
    data = student_data()
    data.to_csv(FOLDER / "students.csv")
    averages = data[SUBJECTS].mean()
    print("Subject averages:\n", averages)
    print(data[["Total", "Percentage", "Grade"]])
    mean = data["Percentage"].mean()
    fig, ax = chart("Average marks by subject", f"{len(data)} students  /  Each subject is worth 100 marks")
    bars = ax.bar(SUBJECTS, averages, color=COLORS, width=0.62)
    for bar, mark in zip(bars, averages):
        ax.text(bar.get_x() + bar.get_width() / 2, max(mark, mean) + 2,
                f"{mark:.1f}", ha="center", va="bottom", color=INK, weight="bold")
    ax.axhline(mean, color=INK, linestyle="--", linewidth=1.2, label=f"Overall average  {mean:.1f}")
    ax.set_ylim(0, 100)
    ax.set_ylabel("Marks", color=INK)
    ax.grid(axis="y", color="#e0e8ed")
    ax.legend(loc="upper right", frameon=False)
    save(fig, "subject_averages.png")

    counts = data["Grade"].value_counts().reindex(list("ABCDF"))
    fig, ax = chart("Grade distribution", f"{len(data)} students  /  Grade {counts.idxmax()} is the largest group ({counts.max()} students)")
    ax.set_position([0.07, 0.055, 0.51, 0.70])
    offset = [0.09 if grade == counts.idxmax() else 0 for grade in counts.index]
    wedges, _, labels = ax.pie(counts, colors=COLORS, explode=offset, autopct="%.0f%%",
                               startangle=90, counterclock=False, pctdistance=0.71,
                               wedgeprops={"edgecolor": "white", "linewidth": 2})
    for i, label in enumerate(labels):
        label.set_color(INK if i == 3 else "white")
        label.set_weight("bold")
    ranges = ["80–100", "70–<80", "60–<70", "40–<60", "Below 40"]
    legend = [f"{g}     {r}%     ({n})" for (g, n), r in zip(counts.items(), ranges)]
    ax.legend(wedges, legend, title="Grade / Score / Students", loc="center left",
              bbox_to_anchor=(1.12, 0.5), labelspacing=1.45, frameon=False)
    save(fig, "grade_distribution.png")

    fig, ax = chart("Distribution of overall percentages", "Each bar covers a 10-point interval across all five subjects")
    ax.hist(data["Percentage"], bins=range(0, 101, 10), color=COLORS[0],
            edgecolor="white", linewidth=2, label=f"Students ({len(data)})")
    ax.axvline(mean, color="#b24730", linestyle="--", linewidth=2, label=f"Mean  {mean:.1f}%")
    ax.set(xlim=(0, 100), xticks=range(0, 101, 10), xlabel="Overall percentage (%)", ylabel="Student count")
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax.grid(axis="y", color="#e0e8ed")
    ax.legend(frameon=False, loc="upper left")
    save(fig, "percentage_histogram.png")


if __name__ == "__main__":
    main()
