alpha = str(input('请输入第一个字母：'))

if alpha == 'm':
    print('是星期一')
elif alpha == 't':
    print('请输入第二个字母：')
    alpha2 = str(input())
    if alpha2 == 'u':
        print('是星期二')   
    elif alpha2 == 'h':
        print('是星期四')
elif alpha == 'w':
    print('是星期三')
elif alpha == 'f':
    print('是星期五')
elif alpha == 's':
    print('请输入第二个字母：')
    alpha2 = str(input())
    if alpha2 == 'a':
        print('是星期六')   
    elif alpha2 == 'u':
        print('是星期日')