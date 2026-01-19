num = int(input("请输入一个整数："))

list1 = list(str(num))
if list1 == list1[::-1]:
    print(f"{num} 是回文数")
else:
    print(f"{num} 不是回文数")