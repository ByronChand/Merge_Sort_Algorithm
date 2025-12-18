def merge_sort(array):

    # Without this if condition, the merge sort operation would continue to run even when the list has been sorted or has no elements in it.
    if len(array) <= 1:
        return
    
    middle_point = len(array) // 2 # array is supposed to be a list so you do // 2 to cut it in half
    left_part = array[:middle_point] # uses slice syntax to look at the left part
    right_part = array[middle_point:]
    
    merge_sort(left_part) # will continue cutting length in half using merge_sort function. does this middle_point = len(array) // 2 over and over again
    merge_sort(right_part)

    left_array_index =  0
    right_array_index = 0
    sorted_index = 0

    # The while loop compares one element from left_part with another in right_part, then adds the smaller element to the main array list. It will continue this operation until there are no elements left to be compared.
    while left_array_index < len(left_part) and right_array_index < len(right_part): # hecks whether the left_array_index is less than the length of left_part and another condition that checks whether right_array_index is less than the length of right_part.
        if left_part[left_array_index] < right_part[right_array_index]: # checks if the element in the left_part is less than the element in the right_part.
            array[sorted_index] = left_part[left_array_index] # When the if condition evaluates to True, it means that the element in the left_part list is smaller than the element it is being compared to in the right_part list. In that case, you can put the element found at left_array_index in left_part within the sorted array.
            left_array_index += 1
        else:
            array[sorted_index] = right_part[right_array_index] # this happens if left is not smaller so smaller numbers are are on the right and it will check those instead
            right_array_index += 1
        sorted_index += 1

    while left_array_index < len(left_part):
        array[sorted_index] = left_part[left_array_index]
        left_array_index += 1
        sorted_index += 1

    while right_array_index < len(right_part):
        array[sorted_index] = right_part[right_array_index]
        right_array_index += 1
        sorted_index += 1

if __name__ == "__main__":
    numbers = [4, 10, 6, 14, 2, 1, 8, 5]
    print('Unsorted array: ')
    print(numbers)
    merge_sort(numbers)
    print('Sorted array: ')
    print(numbers)