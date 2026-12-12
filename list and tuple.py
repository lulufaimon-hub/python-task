'''#list
#1.append
l=[1,2,3,4,4]
l.append(100)#it adds in list 
print(l)
#2.extend
l2=[5,6,7,8]
l.extend(l2)#it extends by adding list
print(l)
#3.remove
l.remove(8)#it removes one value from list
print(l)
#4.min and max
print(min(l))#it gives min value 1
print(max(l))#it gives max value 100
#5.insert
l.insert(200,400)# here we can give two values to add
print(l)
#6.copy
l.copy()#it just copies
print(l)
#7.pop,remove,reverse,index
l.pop()# it removes the last num
print(l)
l.remove(7)#it removes the given num
print(l)
l.reverse()# it reverses the list
print(l)
l.index(1)
print(l)

#8.sort,count,clear
l.sort()# it makes into order
print(l)
l.count(4)
print(l)
l.clear()
print(l)'''

print("---------TUPLE--------")
#tuple

tup=(1,2,3,4,5,5,7,8)
print(tup.count(5))
print(tup.index(5))
mu_gu=("lalala",67)
m=list(mu_gu)#it converts into list
print(m)
m=tuple(mu_gu)#it converts into tuple
print(m)
print(type(mu_gu))#it shows which type
#nestted tuple
l=(1,2,3,3.4,"true","helloi",(3,4,5),[9,8])
print(l)

print("---------SET---------")
a={1,2,3,4,5}
a.add(11)
print(a)
a.pop()
print(a)
a.remove(3)
print(a)
a.discard(4)
print(a)
b={6,7,8,9,0}
a.update(b)
print(a)

























