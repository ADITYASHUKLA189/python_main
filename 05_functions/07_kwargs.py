def print_kwargs(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")
        
        
        
        
print_kwargs(name="shaktimaan",age=4,power="udana")
print_kwargs(name="shaktimaan",age=4)