def func(s):
    strs = s.split('.')
    res = ''
    for i in strs:
       #十进制转二进制高位补零
       #'{:08b}'.format(val)
       res += '{:08b}'.format(int(i))   #将字符串转化为2进制加进res
       #：格式化说明符的开始，0：用零填充空白，8：总宽度为8位，b:二进制格式
    return int(res,2)

print(func('114.55.207.244'))