import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random


# ─────────────────────────────────────────
#  SORTING ALGORITHMS (generator-based)
# ─────────────────────────────────────────

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
            yield arr, j, j + 1

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
            yield arr, j, min_idx
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        yield arr, i, min_idx

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            yield arr, j + 1, i
        arr[j + 1] = key
        yield arr, j + 1, i

def merge_sort(arr):
    if len(arr) <= 1:
        return
    yield from _merge_sort(arr, 0, len(arr) - 1)

def _merge_sort(arr, left, right):
    if left < right:
        mid = (left + right) // 2
        yield from _merge_sort(arr, left, mid)
        yield from _merge_sort(arr, mid + 1, right)
        yield from _merge(arr, left, mid, right)

def _merge(arr, left, mid, right):
    left_part = arr[left:mid + 1]
    right_part = arr[mid + 1:right + 1]
    i = j = 0
    k = left
    while i < len(left_part) and j < len(right_part):
        if left_part[i] <= right_part[j]:
            arr[k] = left_part[i]
            i += 1
        else:
            arr[k] = right_part[j]
            j += 1
        k += 1
        yield arr, k - 1, right
    while i < len(left_part):
        arr[k] = left_part[i]
        i += 1
        k += 1
        yield arr, k - 1, right
    while j < len(right_part):
        arr[k] = right_part[j]
        j += 1
        k += 1
        yield arr, k - 1, right

# ─────────────────────────────────────────
#  VISUALIZER
# ─────────────────────────────────────────

def visualize(algorithm_name, arr, generator):
    fig, ax = plt.subplots(figsize=(12, 6))
    fig.patch.set_facecolor('#1e1e2e')
    ax.set_facecolor('#1e1e2e')

    bar_rects = ax.bar(
        range(len(arr)), arr,
        color='#89b4fa',
        edgecolor='#1e1e2e',
        linewidth=0.5
    )

    ax.set_xlim(0, len(arr))
    ax.set_ylim(0, int(max(arr) * 1.1))
    ax.set_title(
        f'Sorting Visualizer — {algorithm_name}',
        color='#cdd6f4', fontsize=16, fontweight='bold', pad=15
    )
    ax.set_xlabel('Index', color='#a6adc8', fontsize=11)
    ax.set_ylabel('Value', color='#a6adc8', fontsize=11)
    ax.tick_params(colors='#6c7086')
    for spine in ax.spines.values():
        spine.set_edgecolor('#313244')

    iteration_text = ax.text(
        0.02, 0.95, '', transform=ax.transAxes,
        color='#a6e3a1', fontsize=11
    )

    comparisons = [0]

    def update(frame):
        arr_state, idx1, idx2 = frame
        comparisons[0] += 1
        for rect, val in zip(bar_rects, arr_state):
            rect.set_height(val)
            rect.set_color('#89b4fa')
        bar_rects[idx1].set_color('#f38ba8')
        bar_rects[idx2].set_color('#a6e3a1')
        iteration_text.set_text(f'Comparisons: {comparisons[0]}')

    ani = animation.FuncAnimation(
        fig, update,
        frames=generator,
        interval=60,
        repeat=False,
        cache_frame_data=False
    )

    plt.tight_layout()
    plt.show()

# ─────────────────────────────────────────
#  MENU
# ─────────────────────────────────────────

def get_algorithm(choice, arr):
    algorithms = {
        '1': ('Bubble Sort',    bubble_sort),
        '2': ('Selection Sort', selection_sort),
        '3': ('Insertion Sort', insertion_sort),
        '4': ('Merge Sort',     merge_sort),
    }
    if choice not in algorithms:
        return None, None
    name, func = algorithms[choice]
    return name, func(arr)

def main():
    print("\n" + "=" * 45)
    print("   🔵  SORTING VISUALIZER — by Kratika")
    print("=" * 45)
    print("  [1] Bubble Sort")
    print("  [2] Selection Sort")
    print("  [3] Insertion Sort")
    print("  [4] Merge Sort")
    print("=" * 45)

    choice = input("  Choose algorithm (1-4): ").strip()
    size   = input("  Array size (default 40): ").strip()
    size   = int(size) if size.isdigit() else 40

    arr = random.sample(range(1, 201), min(size, 200))

    name, gen = get_algorithm(choice, arr[:])
    if name is None:
        print("  ❌ Invalid choice!")
        return

    print(f"\n  ✅ Visualizing {name} on {size} elements...\n")
    visualize(name, arr, gen)

if __name__ == "__main__":
    main()
