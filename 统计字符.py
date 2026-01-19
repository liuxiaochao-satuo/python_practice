str = str(input("请输入字符串："))

space = 0
num = 0
alpha = 0
other = 0
for i in str:
    if i.isspace():
        space += 1
    elif i.isdigit():
        num += 1
    elif i.isalpha():
        alpha += 1
    else:
        other += 1
print("空格数量：", space)
print("数字数量：", num)
print("字母数量：", alpha)
print("其他字符数量：", other)