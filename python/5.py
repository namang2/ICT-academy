#understnading generator
def asdf(a):
    i=0
    while i<=a:
        yield i
        i+=1

for i in asdf(5):
    print(i)
    

#understanding decorator
def dec(func):
    def wrapper():
        print("Something")
        a=func*2
        return a
    return wrapper

@dec
def asdf():
    return 5+6

#exmple of decorator
def dec(func):
    def wrapper(*a,**ka):
        print("something")
        var=func(*a,**ka)
        return var
    return wrapper

@dec
def acd():
    print("hello")
    
    
