"""
CISC 121 Final Project
Step 4 — Add Interactivity with a Python UI Library (Gradio)

This Gradio app:
- Takes a list of integers + a target integer
- Validates inputs and displays friendly error messages
- Sorts the list using Selection Sort (preprocessing for Binary Search)
- Runs Linear Search (original list) and Binary Search (sorted list)
- Shows step-by-step traces + comparison counts + summary (who is more efficient)
"""

import gradio as gr


# -----------------------------
# Input parsing + validation
# -----------------------------
def parseIntegerList(list_string: str):
    """Return (list_of_ints, error_message)."""
    if list_string is None or list_string.strip() == "":
        return None, "Error: List cannot be empty. Enter integers separated by commas or spaces."

    cleaned = list_string.replace(",", " ")
    tokens = cleaned.split()
    if len(tokens) == 0:
        return None, "Error: No integers detected. Try: 10, 3, -2, 7"

    numbers = []
    for tok in tokens:
        try:
            numbers.append(int(tok))
        except ValueError:
            return None, f"Error: '{tok}' is not an integer. Use whole numbers only."
    return numbers, None


def parseTargetValue(target_string: str):
    """Return (target_int, error_message)."""
    if target_string is None or target_string.strip() == "":
        return None, "Error: Target cannot be empty."

    try:
        return int(target_string.strip()), None
    except ValueError:
        return None, f"Error: '{target_string}' is not an integer target."


# -----------------------------
# Selection Sort (preprocessing)
# -----------------------------
def selectionSortIntegerList(integer_list):
    """Return (sorted_list, sort_steps_text)."""
    sorted_list = integer_list[:]
    steps = []
    n = len(sorted_list)

    steps.append("Selection Sort (preprocessing for Binary Search):")
    steps.append(f"Start: {sorted_list}")

    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if sorted_list[j] < sorted_list[min_index]:
                min_index = j

        if min_index != i:
            sorted_list[i], sorted_list[min_index] = sorted_list[min_index], sorted_list[i]
            steps.append(f"Pass {i+1}: swap index {i} with min_index {min_index} → {sorted_list}")
        else:
            steps.append(f"Pass {i+1}: index {i} already smallest → {sorted_list}")

    steps.append("Done sorting.")
    return sorted_list, "\n".join(steps)


# -----------------------------
# Searching algorithms + traces
# -----------------------------
def runLinearSearch(integer_list, target_value):
    """Return (found_index, comparisons, trace_text)."""
    comparisons = 0
    trace = []
    trace.append("Linear Search Trace:")
    trace.append(f"List: {integer_list}")
    trace.append(f"Target: {target_value}\n")

    for i in range(len(integer_list)):
        comparisons += 1
        trace.append(f"Step {comparisons}: compare target {target_value} with list[{i}] = {integer_list[i]}")
        if integer_list[i] == target_value:
            trace.append(f"MATCH found at index {i}")
            trace.append(f"Total comparisons: {comparisons}")
            return i, comparisons, "\n".join(trace)

    trace.append("Target not found")
    trace.append(f"Total comparisons: {comparisons}")
    return -1, comparisons, "\n".join(trace)


def runBinarySearch(sorted_list, target_value):
    """Return (found_index, comparisons, trace_text)."""
    low = 0
    high = len(sorted_list) - 1
    comparisons = 0
    step = 0
    trace = []

    trace.append("Binary Search Trace (sorted list required):")
    trace.append(f"Sorted list: {sorted_list}")
    trace.append(f"Target: {target_value}\n")

    while low <= high:
        step += 1
        mid = (low + high) // 2
        comparisons += 1

        trace.append(f"Step {step}: low={low}, high={high}, mid={mid}, value={sorted_list[mid]}")
        if sorted_list[mid] == target_value:
            trace.append(f"MATCH found at index {mid} (in sorted list)")
            trace.append(f"Total comparisons: {comparisons}")
            return mid, comparisons, "\n".join(trace)
        elif sorted_list[mid] < target_value:
            trace.append("Target larger → search RIGHT half\n")
            low = mid + 1
        else:
            trace.append("Target smaller → search LEFT half\n")
            high = mid - 1

    trace.append(" Target not found")
    trace.append(f"Total comparisons: {comparisons}")
    return -1, comparisons, "\n".join(trace)


def compareSearchEfficiency(lin_comp, bin_comp):
    if lin_comp < bin_comp:
        return "Linear Search"
    if bin_comp < lin_comp:
        return "Binary Search"
    return "Tie"


# -----------------------------
# Gradio controller
# -----------------------------
def runSearchRace(list_string, target_string):
    # Validate list
    integer_list, list_error = parseIntegerList(list_string)
    if list_error is not None:
        return list_error, "", "", ""

    # Validate target
    target_value, target_error = parseTargetValue(target_string)
    if target_error is not None:
        return target_error, "", "", ""

    # Sort for binary search
    sorted_list, sort_trace = selectionSortIntegerList(integer_list)

    # Run searches
    lin_index, lin_comp, lin_trace = runLinearSearch(integer_list, target_value)
    bin_index, bin_comp, bin_trace = runBinarySearch(sorted_list, target_value)

    winner = compareSearchEfficiency(lin_comp, bin_comp)

    # Summary
    summary_lines = []
    summary_lines.append("RESULT SUMMARY")
    summary_lines.append(f"Original list (Linear Search): {integer_list}")
    summary_lines.append(f"Sorted list (Binary Search):   {sorted_list}")
    summary_lines.append(f"Target: {target_value}\n")

    if lin_index != -1:
        summary_lines.append(f"Linear Search: FOUND at index {lin_index} after {lin_comp} comparisons.")
    else:
        summary_lines.append(f"Linear Search: NOT FOUND after {lin_comp} comparisons.")

    if bin_index != -1:
        summary_lines.append(f"Binary Search: FOUND at index {bin_index} (sorted list) after {bin_comp} comparisons.")
    else:
        summary_lines.append(f"Binary Search: NOT FOUND after {bin_comp} comparisons.")

    summary_lines.append(f"\nMost efficient for this input: {winner}")

    return "\n".join(summary_lines), sort_trace, lin_trace, bin_trace


# -----------------------------
# Simple, beginner-friendly UI
# -----------------------------
with gr.Blocks() as demo:
    gr.Markdown(
        """
# 🔍 Search Race (Linear vs Binary)

Enter a list of integers and a target integer.  
The app will **sort the list using Selection Sort** (for Binary Search), then show step-by-step traces for both searches.
        """
    )

    with gr.Row():
        list_input = gr.Textbox(
            label="Integer List (comma or space separated)",
            placeholder="Example: 10, 3, 7, 1, 9, 12"
        )
        target_input = gr.Textbox(
            label="Target Integer",
            placeholder="Example: 7"
        )

    run_button = gr.Button("Run Search Race")

    summary_output = gr.Textbox(label="Summary", lines=10)
    sort_output = gr.Textbox(label="Selection Sort Steps (preprocessing)", lines=10)
    linear_output = gr.Textbox(label="Linear Search Steps", lines=14)
    binary_output = gr.Textbox(label="Binary Search Steps", lines=14)

    run_button.click(
        fn=runSearchRace,
        inputs=[list_input, target_input],
        outputs=[summary_output, sort_output, linear_output, binary_output]
    )

    gr.Examples(
        examples=[
            ["10, 3, 7, 1, 9, 12", "7"],
            ["1 2 3 4 5 6 7 8 9 10", "10"],
            ["5 5 5 5 5", "5"],
            ["2, 4, 6, 8, 10, 12", "9"]
        ],
        inputs=[list_input, target_input],
        label="Example Inputs"
    )

if __name__ == "__main__":
    demo.launch()

