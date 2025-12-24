import time

def timer(func):
    def wrapper(*args,**kwargs):
        start=time.time()
        result=func(*args,**kwargs)
        end=time.time()
        print(f"{func.__name__} ran in {end-start} sec time")
        print(result)
        return result
    return wrapper



# using decorator in this function such that it pass through timer
@timer
def example_function(n):
    time.sleep(n)
    
example_function(5)