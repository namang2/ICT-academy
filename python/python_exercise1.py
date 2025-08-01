#calculating the sum of items in the list
a=[1,2,3,4,5,6,7,8,9]
sum=0
for i in a:
    sum=sum+i
print("the sum of the items is ",sum)


#calculating multiply itmes in list
b=[1,2,3,4,5,6,7,8,9]
multiply=1
for i in b:
    multiply=multiply*i
    
print("the multiplication of the items is ",multiply)

#calculating the largest element in the list
maxi=-1
c=[23,45,67,32,1,67,98,76]
for i in c:
    if(maxi<i):
        maxi=i
        
print("the maximum element among the list is" ,maxi)


#calculating the smallest element in the list
c=[23,45,67,32,1,67,98,76]
mini=c[0]
for i in c:
    if(mini>i):
        maxi=i
        
print("the minimum element among the list is" ,mini)

#program of count string with same start and end
a=['abc','xyz','aba','1221']
count=0
flag=1
for i in a:
    x=0
    y=len(i)-1
    while x<y:
        if(a[x]!=a[y]):
            flag=0
            break
        x=x+1
        y=y-1
        
    if flag==1:
        count=count+1

print("the ans is ",count) 