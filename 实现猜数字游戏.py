import random


target = random.randint(0, 100)

count = 0
num = int(input("开始猜谜吧："))
while count < 6:

    if num != target:
        print("猜错了！")
        num = int(input("请再猜一猜："))
        count = count + 1
        continue
    elif num == target:
        print("恭喜你！猜对了！")
        break
if count == 6:
    print('很遗憾，你的机会用完了')