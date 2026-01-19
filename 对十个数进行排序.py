i = 0
list = []
for i in range(1, 4):
    num = int(input(f'请输入第{i}个数：'))
    list.append(num)

list.sort()
print(f'三个数由小到大的顺序为：{list}')

# a = map(int, input().split())
# a = list(a)
# a.sort()
# print(a)  