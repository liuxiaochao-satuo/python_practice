n = 0
a = 2
b = 1
sum = 0
while n < 20:
    sum = a/b + sum
    a = a + b
    b = a - b
    n = n + 1
print(f"前20项之和为：{sum:.2f}")