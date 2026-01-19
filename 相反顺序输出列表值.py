list = [1,2, 3, 4, 5]
list_copy = list[::-1]
for i in range(len(list)):
    print(f"列表倒数第{i + 1}的值为：{list_copy[i]}")

#list.reverse()