def add(num):
    if num==0:
        return 1
    elif num==1:
        return 1
    return num*add(num-1)

print(add(5))