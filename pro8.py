num=4
for row in range(num,0,-1):
    for sp in range(num-row):
        print(' ',end=' ')
    for col in range(1,2*row):
        print('*',end=' ')
    print()        