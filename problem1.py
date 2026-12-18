def count_distinct_even(nums: list)->int:
    result=0
    for i in nums:
        if nums.count(i)==1 and i%2==0:
            result+=1

    return result

print(count_distinct_even([2, 4, 6, 4, 2, 8]))
# Output: 2
