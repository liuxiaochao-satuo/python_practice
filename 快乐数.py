def change(X):
    sum = 0
    while X > 0:
        j = X % 10
        sum = sum + j*j
        X = X // 10
    return sum
 
def happynum(num):
    while num > 9:
        num = change(num)
    if num == 1:
        return True
    else:
        return False
        
print(happynum(19))