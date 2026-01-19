
sum2 = 0
for i in range(1, 21):
    sum1 = 1
    for j in range(1, i + 1):
        sum1 = sum1 * j 
    sum2 = sum1 + sum2
print(f"前20项阶乘和为：{sum2}")