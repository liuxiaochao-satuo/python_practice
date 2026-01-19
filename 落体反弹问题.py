heigh = 100
sum = 100
for i in range(10):
    heigh = heigh / 2
    sum = sum + heigh * 2

print(f"第10次落地时，共经过{sum:.2f}米，第10次反弹{heigh:.2f}米")