def sort_subarray_by_insertion(arr, left, right):
    comparisons = 0
    shifts = 0

    for current_idx in range(left + 1, right + 1):
        target = arr[current_idx]
        target_pos = left

        for scan_idx in range(current_idx - 1, left - 1, -1):
            comparisons += 1
            if arr[scan_idx] > target:
                arr[scan_idx + 1] = arr[scan_idx]
                shifts += 1
            else:
                target_pos = scan_idx + 1
                break

        arr[target_pos] = target

    return comparisons, shifts


def merge_halves(arr, left, mid, right):
    left_half = arr[left : mid + 1]
    right_half = arr[mid + 1 : right + 1]

    l_ptr = 0
    r_ptr = 0
    out_idx = left
    comparisons = 0

    while l_ptr < len(left_half) and r_ptr < len(right_half):
        comparisons += 1
        if left_half[l_ptr] <= right_half[r_ptr]:
            arr[out_idx] = left_half[l_ptr]
            l_ptr += 1
        else:
            arr[out_idx] = right_half[r_ptr]
            r_ptr += 1
        out_idx += 1

    while l_ptr < len(left_half):
        arr[out_idx] = left_half[l_ptr]
        l_ptr += 1
        out_idx += 1

    while r_ptr < len(right_half):
        arr[out_idx] = right_half[r_ptr]
        r_ptr += 1
        out_idx += 1

    return comparisons


def hybrid_sort(arr, left, right, threshold):
    segment_size = right - left + 1
    if segment_size <= threshold:
        return sort_subarray_by_insertion(arr, left, right)

    if left >= right:
        return 0, 0

    mid = left + (right - left) // 2
    left_comps, left_shifts = hybrid_sort(arr, left, mid, threshold)
    right_comps, right_shifts = hybrid_sort(arr, mid + 1, right, threshold)
    merge_comps = merge_halves(arr, left, mid, right)

    return left_comps + right_comps + merge_comps, left_shifts + right_shifts


original_data = [38, 27, 43, 3, 9, 82, 10, 19, 50, 2, 15, 7]

print("original array:", original_data)
print("-" * 60)

for k in [2, 4, 8]:
    working_copy = original_data[:]
    comps, shifts = hybrid_sort(working_copy, 0, len(working_copy) - 1, k)

    print(f"Cutoff when k = {k}:")
    print(f" array: {working_copy}")
    print(f" comps = {comps} | shifts = {shifts}")
    print("-" * 60)