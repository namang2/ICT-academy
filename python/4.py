#opps
#we does not have constructor thats why we use magic method and dundar method
'''
class class1:
    def _init__(self): #self is like this keyword in c++
        pass
    id=10
    name='naman'

#self significance is it captures the object refernce

obj=class1() #in this we are calling a initializaion function ->the function that s written _init__ is called in this line becuse it by default call the init function


#inheritance
class class2(class1):
    add="abcd"
    
obj=class2()
print(obj.name)
'''

'''
#multilevel inheritance
class class1:
    a=10
class class2(class1):
    b=10
class class3(class2):
    c=30

obj=class3()
print(obj.a)
    
#multiple inheritance
class class4(class2):
    t=10
class class4(class3):
    f=10
'''

#note->In polymorphism in one class same name function cannot occur it create namespace error