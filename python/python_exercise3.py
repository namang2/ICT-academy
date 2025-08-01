#program of creating a class ans display its namespace
'''
import array
for i in array.__dict__:
    print(i)
  
   
#program of creating a class and display its namespace
class class1:
    data=4
    name="hello"
    
print(class1.__dict__)
    
 '''

#program of creating a instance of a class and display its namespace
class class2:
    def __init__(self,data,name):
        self.data=data
        self.name=name
        pass
obj=class2(23,"naman")
print(obj.__dict__)

#program of access builtins module import abs(),show docs and absolute value
import builtins
print(builtins.abs(-155))


#program of function student and show arguments names using attributes
def student(id,name):
    print(id)
    print(name)
student(2,"naman")


