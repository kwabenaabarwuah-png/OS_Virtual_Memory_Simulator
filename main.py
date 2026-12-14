
# VALLEY VIEW UNIVERSITY
# OPERATING SYSTEMS - FALL 2026
# PAGE REPLACEMENT SIMULATOR
# Developed by Kwabena

from modules.page_replacement import fifo, lru, optimal, clock


# Page requests
reference_string = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]

# Number of memory frames
frame_count = 3


def display_results(algorithm_name, result):

    print("\n==========", algorithm_name, "==========")

    print("Page\tFrames\t\tStatus\tReplaced")

    for step in result["trace"]:

        print(
            step["page"],
            "\t",
            step["frames"],
            "\t",
            step["status"],
            "\t",
            step["replaced_page"]
        )

    print("\nTotal Hits:", result["total_hits"])
    print("Total Faults:", result["total_faults"])

    print(
        "Fault Rate:",
        round(result["fault_rate"] * 100, 2),
        "%"
    )


# Run FIFO
fifo_result = fifo(reference_string, frame_count)

# Run LRU
lru_result = lru(reference_string, frame_count)


# Display both results
display_results("FIFO SIMULATION", fifo_result)
display_results("LRU SIMULATION", lru_result)
# Run Optimal
optimal_result = optimal(reference_string, frame_count)

# Display Optimal results
display_results("OPTIMAL SIMULATION", optimal_result)# Run Clock
clock_result = clock(reference_string, frame_count)

# Display Clock results
display_results("CLOCK SIMULATION", clock_result)
# ==================================================
# INPUT VALIDATION TEST
# ==================================================

print("\n========== INPUT VALIDATION TEST ==========")

try:
    test_result = fifo([1, 2, 3], 0)

except ValueError as error:
    print("Error handled successfully:", error)


# Test empty reference string
empty_result = fifo([], 3)

print("\nEmpty reference string test:")
print("Total Hits:", empty_result["total_hits"])
print("Total Faults:", empty_result["total_faults"])
print("Fault Rate:", empty_result["fault_rate"])



from modules.page_replacement import simulate_page_replacement

print("\n========== ALGORITHM PERFORMANCE COMPARISON ==========")

reference_string = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
frame_count = 3

algorithms = ["FIFO", "LRU", "OPTIMAL", "CLOCK"]

results = {}

for algorithm in algorithms:

    result = simulate_page_replacement(
        reference_string,
        frame_count,
        algorithm
    )

    results[algorithm] = result


print("\nReference String:", reference_string)
print("Number of Frames:", frame_count)

print("\n------------------------------------------------")
print(f"{'Algorithm':<12}{'Hits':<10}{'Faults':<12}{'Fault Rate':<12}")
print("------------------------------------------------")

for algorithm, result in results.items():

    print(
        f"{algorithm:<12}"
        f"{result['total_hits']:<10}"
        f"{result['total_faults']:<12}"
        f"{result['fault_rate'] * 100:.2f}%"
    )

print("------------------------------------------------")


print("\n========== INVALID ALGORITHM TEST ==========")

try:
    simulate_page_replacement(
        [1, 2, 3],
        3,
        "UNKNOWN"
    )
except ValueError as error:
    print("Error handled successfully:", error)
