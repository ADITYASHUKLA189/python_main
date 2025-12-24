def findeven(n):
    for i in range (2,n+1,2):
             yield i

for num in findeven(10):
    print(num)