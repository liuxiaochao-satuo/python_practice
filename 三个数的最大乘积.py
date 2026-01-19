def func(list):
    list.sort()     #排序
    return max(list[0]*list[1]*list[-1],
               list[-1]*list[-2]*list[-3]) #

print(func([-1,-3,-5,0,1,2]))