score = int(input("请输入成绩："))
if score >= 90:
    print("成绩A")
elif 60 <= score < 89:
    print("成绩B")
elif score < 60:
    print("成绩C")