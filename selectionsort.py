def selection_sort(arr):
    n = len(arr)
    
    for i in range(n):
        # Assume current index is the minimum
        min_index = i
        
        # Find the minimum element in remaining unsorted array
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        
        # Swap the found minimum element with the first element
        arr[i], arr[min_index] = arr[min_index], arr[i]
    
    return arr

# Example usage
arr = [29, 10, 14, 37, 13]
print(selection_sort(arr))