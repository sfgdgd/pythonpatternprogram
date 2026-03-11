num=5
for row in range(1,num+1):
    for sp in range(num-row):
        print('',end=' ')
    for col in range(1,2*row):
        print('*',end=' ')
    print()            