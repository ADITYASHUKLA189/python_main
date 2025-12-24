def sum_all(*args):
    for i  in args:
        print(i,end=' ')
    return args

print(sum_all(1,2))
# print(sum_all(1,2,3))
# print(sum_all(1,2,3,4))