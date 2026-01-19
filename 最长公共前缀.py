def func(strs):
    n = len(strs)   #拿到字符串组的长度
    if n == 0:
        return ''
    for i in range(len(strs[0])):   #第一个字符串的长度
        temp = strs[0][i]           #拿到第一个字符串字符
        for j in range(1,n):        #开始向后面的字符串比较
            #若后面字符串长度等于比较的字符长度或者当前比较的字符不相等
            if i == len(strs[j]) or temp != strs[j][i]: 
                return strs[0][0:i]
    return strs[0]

list = ['abcd','abc','abcdefgs']

print(func(list))