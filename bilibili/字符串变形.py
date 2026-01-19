def func(s):
    list = s.split(' ')         #将字符串用空格分开
    list = list[::-1]           #反转
    s = ''                      #创建新的空字符串，准备接受结果
    for i in list:              #获取字符串组里的字符串
        i = i.swapcase()        #大小写转换方法调用
        s = s + i               #存进新的空字符串组
        s = s + ' '             #用空格隔开
    return s

print(func('Hello World'))