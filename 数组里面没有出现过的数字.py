#输入
#[2，1，4，5，1，2]
#返回值
#[3,6]

def func(nums):
    nums.sort()
    mp = []
    for i in range(len(nums)):
        if nums[i + 1] - nums[i] == 2:
            mp.append(nums[i] + 1)

    return mp

print(func([2,1,4,5,1,2]))

def func2(nums):
    l = [i for i in range(1,len(nums) + 1)]
    l2 = []
    nums = set(nums)        #集合不存在相同的数字
    for o in l:
        if o in nums:
            continue
        else:
            l2.append(o)
    return l2