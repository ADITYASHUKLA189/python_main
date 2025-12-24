marks=int(input("enter your marks"))

if marks>=101:
    print("check your marks")
    exit()
if marks>90:
    print("grade","A")
elif marks>80:
    print("grafe","B")
elif marks>70:
    print("grade","c")
elif marks>60:
    print("grade","d")
else:
    print("grade","f")