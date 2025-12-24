def chaicoder(num):
    def chai(x):
        return x**num
    return chai
f=chaicoder(2)
print(f(2))
