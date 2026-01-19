def func(str):
    for i in range(len(str)):
        if str[i] in str[i+1:]:     #判断该字符右边是否存在一样的字符
            return False
    return True

print(func('cdec'))