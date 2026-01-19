a = int(input('请输入三角形的第一条边长：'))
b = int(input('请输入三角形的第二条边长：'))
c = int(input('请输入三角形的第三条边长：'))

# 计算半周长
s = (a + b + c) / 2

# 计算面积
area = (s * (s - a) * (s - b) * (s - c)) ** 0.5

print(f'三角形的面积为：{area}')