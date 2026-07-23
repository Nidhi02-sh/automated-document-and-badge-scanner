def find_pair_with_sum(arr, target_sum):
    seen = {}
    for i, num in enumerate(arr):
        complement = target_sum - num
        if complement in seen:
            # Returns the indices of the pair
            return (seen[complement], i)
        seen[num] = i
    return None
nums = [2, 7, 11, 15]
target = 18
print("Pair indices:", find_pair_with_sum(nums, target)) 