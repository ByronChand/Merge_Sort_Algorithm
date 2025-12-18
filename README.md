# Merge Sort in Python

This repository contains a Python implementation of the **Merge Sort** algorithm, a classic **divide-and-conquer sorting algorithm**. Merge Sort efficiently sorts an array or list of numbers by repeatedly dividing it into halves and merging the sorted halves.

---

## Table of Contents

* [Introduction](#introduction)
* [How Merge Sort Works](#how-merge-sort-works)
* [Code Explanation](#code-explanation)
* [Example](#example)
* [Time Complexity](#time-complexity)
* [How to Run](#how-to-run)

---

## Introduction

**Merge Sort** is a recursive algorithm that breaks down a list into smaller sublists until each sublist has one element or is empty. Then, it merges the sublists in a sorted order to produce a fully sorted list.

It is known for being **stable** and having a consistent **time complexity of O(n log n)**, making it more efficient than simple algorithms like Bubble Sort or Insertion Sort, especially for large lists.

---

## How Merge Sort Works

Merge Sort works in **three main steps**:

1. **Divide:** Split the list into two halves.
2. **Conquer:** Recursively sort each half using merge sort.
3. **Combine (Merge):** Merge the two sorted halves back together into a single sorted list.

The merging step compares elements from the two halves and arranges them in ascending order.

---

## Code Explanation

Here’s a detailed step-by-step explanation of the code:

### 1. Function Definition

```python
def merge_sort(array):
```

We define a function `merge_sort` that takes a list called `array` as input.

---

### 2. Base Case

```python
if len(array) <= 1:
    return
```

* If the list has **0 or 1 element**, it is already sorted.
* This stops the recursion from going further.

---

### 3. Splitting the List

```python
middle_point = len(array) // 2
left_part = array[:middle_point]
right_part = array[middle_point:]
```

* `middle_point` finds the index in the middle of the array.
* `left_part` and `right_part` split the array into two halves using **slicing**.

---

### 4. Recursive Sorting

```python
merge_sort(left_part)
merge_sort(right_part)
```

* The function calls itself on the left and right halves.
* This continues until all sublists have 0 or 1 element.

---

### 5. Merging the Halves

We use **three pointers** to track positions in the arrays:

```python
left_array_index = 0
right_array_index = 0
sorted_index = 0
```

#### Step 5a: Compare and Merge

```python
while left_array_index < len(left_part) and right_array_index < len(right_part):
    if left_part[left_array_index] < right_part[right_array_index]:
        array[sorted_index] = left_part[left_array_index]
        left_array_index += 1
    else:
        array[sorted_index] = right_part[right_array_index]
        right_array_index += 1
    sorted_index += 1
```

* Compare elements from `left_part` and `right_part`.
* Place the smaller element in the original `array`.
* Move pointers forward accordingly.

#### Step 5b: Add Remaining Elements

```python
while left_array_index < len(left_part):
    array[sorted_index] = left_part[left_array_index]
    left_array_index += 1
    sorted_index += 1

while right_array_index < len(right_part):
    array[sorted_index] = right_part[right_array_index]
    right_array_index += 1
    sorted_index += 1
```

* If one sublist is exhausted, append the remaining elements from the other sublist.

---

### 6. Running the Code

```python
if __name__ == "__main__":
    numbers = [4, 10, 6, 14, 2, 1, 8, 5]
    print('Unsorted array: ')
    print(numbers)
    merge_sort(numbers)
    print('Sorted array: ')
    print(numbers)
```

* This block demonstrates the usage of `merge_sort`.
* It prints the array before and after sorting.

---

## Example

**Input:**

```
[4, 10, 6, 14, 2, 1, 8, 5]
```

**Output:**

```
Unsorted array:
[4, 10, 6, 14, 2, 1, 8, 5]
Sorted array:
[1, 2, 4, 5, 6, 8, 10, 14]
```

---

## Time Complexity

| Case         | Time Complexity |
| ------------ | --------------- |
| Best Case    | O(n log n)      |
| Average Case | O(n log n)      |
| Worst Case   | O(n log n)      |

* **Space Complexity:** O(n), due to temporary sublists created during merging.
* Merge Sort is **stable**, meaning it preserves the relative order of equal elements.

---

## How to Run

1. Save the code in a file called `merge_sort.py`.
2. Open a terminal and navigate to the file directory.
3. Run the file with:

```bash
python merge_sort.py
```

4. You will see the unsorted and sorted arrays printed to the console.