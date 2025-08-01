#program of generator
'''
#program of cube generator
def cube(n):
    for i in range(1,n):
        yield i*i*i

for i in cube(5):
    print(i)
    
    
#program of random generator in a given range
import random
def random_number(n):
    while True:
        yield random.randint(1,n)

n=6
random_n=random_number(n)
for _ in range(10):
    print(next(random_n))
'''  
    
'''   
#problems related to decorator
def decorator(func):
    def wrap(*args, **kwargs):
        print(f"Calling {func.__name__} with args: {args}, kwargs: {kwargs}")
        
        result = func(*args, **kwargs)
        
        print(f"{func.__name__} returned: {result}")
        
        return result
    return wrap

@decorator
def multiply_numbers(x, y):
    return x * y

result = multiply_numbers(10, 20)
print("Result:", result)
'''

#problems related to exception handling
#program of Handling ZeroDivisionError Exception
'''
n=int(input("enter the number: "))
n1=10
try:
    n1/n
except:
    print("the number is divided by zero")
'''    
    
#program of Validate Integer Input and Raise ValueError

try:
    n=int(input("enter the number: "))
    product=2*n
except:
    print("the value you have enter is not a proper int value")

