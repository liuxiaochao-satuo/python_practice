def func(s):
    S1 = ' '
    for i in s:
        if i != ' ':
            S1 = S1 + i
        else:
            S1 = S1 + '%'
    return S1

print(func(' sf sf sf '))