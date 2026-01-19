n = int(input('请输入第n项：'))
fibs = [1, 1]
for i in range(2, n):
    fibs.append(fibs[-1] + fibs[-2])
print(f'斐波那契数列第{n}项为：{fibs[n-1]}')