list = [1,2,3,4,5,7,8]
num = int(input("请输入要插入的数字："))
for i in range(len(list)):

    if list[i] < num < list[i + 1]:
        list.insert(i + 1, num)
print(list)