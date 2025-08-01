#program to calculate the maximum from 3 numbers
def func1(a,b,c):
    if(a>b and a>c):
        print("the maximum from 3 number is ",a)
        
    elif(b>a and b>c):
        print("the maximum from 3 number is ",b)
        
    else:
        print("the maximum from 3 number is ",c)
        
func1(11,2,3)

#program of sum of all numbers in a list
def func2(d):
    sum=0
    for i in d:
       sum=sum+i 
    print("the sum of all the value is ",sum)
    
func2([4,5,6,7,8])

#program of multipling all numbers in the list
def func3(d):
    multiply=1
    for i in d:
       multiply=multiply*i 
    print("the multiply of all the value is ",multiply)
    
func3([4,5,6,7,8])

#program of reversing a string
def func4(str):
    print("the revered string is ",str[::-1])

func4("hello")

#program of calculating factorial of a number
def func5(a):
    fact=1
    for i in range(1,a+1):
        fact=fact*i
    print("the factorial is ",fact)
func5(6)


#program of calcluting a lambda function
var=lambda a,b:a+b
print(var(10,15))


#program that multipies two number
def func6(y):
    return lambda a:a*y
ans=func6(15)
print("the multiply of both the number is",ans(4))


#program tha tuple sorting lambda
original=[("english",88),("science",90),("math",97),("social",82)]
print(original)

original.sort(key=lambda x:x[1])

print(original)

#program of sorting the dictionary
original2=[{'make':'nokia','model':216,'color':'black'}]
print(original2)

original2.sort(key=lambda x:x[1])

print(original2)