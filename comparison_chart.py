
import matplotlib.pyplot as plt

from modules.page_replacement import simulate_page_replacement


def display_comparison_chart(reference_string, frame_count):

    algorithms = ["FIFO", "LRU", "OPTIMAL", "CLOCK"]

    page_faults = []
    page_hits = []

    for algorithm in algorithms:

        result = simulate_page_replacement(
            reference_string,
            frame_count,
            algorithm
        )

        page_faults.append(result["total_faults"])
        page_hits.append(result["total_hits"])

    # Create the chart
    x = range(len(algorithms))

    plt.figure(figsize=(10, 6))

    plt.bar(x, page_faults, width=0.4, label="Page Faults")

    plt.bar(
        [i + 0.4 for i in x],
        page_hits,
        width=0.4,
        label="Page Hits"
    )

    plt.xlabel("Page Replacement Algorithms")
    plt.ylabel("Number of Occurrences")
    plt.title("Page Replacement Algorithm Performance")

    plt.xticks(
        [i + 0.2 for i in x],
        algorithms
    )

    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":

    reference_string = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    frame_count = 3

    display_comparison_chart(reference_string, frame_count)
