a = int(input('摄氏度按1,华氏度按2'))
b = float(input('请输入温度：'))
if a==1 :
    huashi = b * 1.8 + 32
    print(f'转化后的华氏度为：{huashi}')
elif a==2:
    sheshi = (b - 32)/1.8
    print(f'转化后的摄氏度为：{sheshi}')