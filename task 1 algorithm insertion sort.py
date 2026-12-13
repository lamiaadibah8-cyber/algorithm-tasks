def insertion_sort(numbers):
    values = numbers.copy()
    compare_count = 0
    shift_count = 0

    print(f"array: {values}\n" + "-" * 40)

    for step in range(1, len(values)):
        current = values[step]
        insert_at = 0

        print(f"Pass j = {step} | key = {current}")

        for idx in range(step - 1, -1, -1):
            compare_count += 1
            if values[idx] > current:
                values[idx + 1] = values[idx]
                shift_count += 1
            else:
                insert_at = idx + 1
                break

        values[insert_at] = current

        print(f"array after: {values}")
        print("-" * 40)

    return values, compare_count, shift_count


test_array = [7, 3, 9, 2, 5]

final_array, comparisons, shifts = insertion_sort(test_array)

print(f"sorted array: {final_array}")
print(f"Comparisons: {comparisons}")
print(f"Shifts: {shifts}")