def sortArray(arr):
    low = 0      # pointer for 0's
    mid = 0      # pointer for current element
    high = len(arr) - 1  # pointer for 2's
    
    while mid <= high:
        if arr[mid] == 0:
            # Swap with low pointer and move both forward
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            # Element is already in correct region, just move forward
            mid += 1
        else:  # arr[mid] == 2
            # Swap with high pointer and move high backward
            arr[high], arr[mid] = arr[mid], arr[high]
            high -= 1
            # Don't increment mid, need to check swapped element
    
    return arr

# Test cases
if __name__ == "__main__":
    # Test 1: Mixed array
    arr1 = [0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0, 1]
    print(f"Input:  {arr1}")
    print(f"Output: {sortArray(arr1)}")
    print()