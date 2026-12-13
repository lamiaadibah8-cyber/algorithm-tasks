def sift_down(heap_arr, heap_size, node_idx):
    while True:
        largest_idx = node_idx
        left_child = 2 * node_idx + 1
        right_child = 2 * node_idx + 2

        if left_child < heap_size and heap_arr[left_child] > heap_arr[largest_idx]:
            largest_idx = left_child

        if right_child < heap_size and heap_arr[right_child] > heap_arr[largest_idx]:
            largest_idx = right_child

        if largest_idx == node_idx:
            break

        heap_arr[node_idx], heap_arr[largest_idx] = heap_arr[largest_idx], heap_arr[node_idx]
        node_idx = largest_idx


def build_max_heap(items):
    n = len(items)
    for idx in range(n // 2 - 1, -1, -1):
        sift_down(items, n, idx)
    return items


def heap_sort_full(items, show_steps=False):
    arr = items.copy()
    n = len(arr)
    build_max_heap(arr)

    steps = []
    for end_idx in range(n - 1, 0, -1):
        arr[0], arr[end_idx] = arr[end_idx], arr[0]
        sift_down(arr, end_idx, 0)
        if show_steps:
            steps.append(arr.copy())

    return arr, steps


sample = [16, 14, 10, 8, 7, 9, 3, 2, 4, 1]
sorted_result, pass_snapshots = heap_sort_full(sample, show_steps=True)

print("Original:", sample)
print("Sorted ascending:", sorted_result)
for step_num, snap in enumerate(pass_snapshots, start=1):
    print(f"Step {step_num}: {snap}")