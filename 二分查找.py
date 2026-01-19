def func(nums, target):
    left = 0
    right = len(nums) - 1
    #从数组的首尾开始，直到两个指针相遇
    while left <= right:
        middle = int((left + right) / 2)
        if nums[middle] == target:
            return middle
        if nums[middle] > target:
            right = middle -1 
        else:
            left = middle + 1

    return -1

list = [1,3,5,7,9]
target = 7
print(func(list,target))