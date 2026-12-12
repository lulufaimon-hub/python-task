'''a=input("enter a string: ")
print(a[::-1])
b=input("enter a string: ")
if b==b[::-1]:
    print("it is palindrome")
else:
    print("it is not palindrome")
c=input("enter a string: ")
count=0
for ch in c:
    if ch in "AEIOUaeiou":
        count += 1
        print("vowels=",count)
d=input("enter a string: ")
count=0
for ch in d:
    if ch.isalpha and not ch in "AEIOUaeiou":
        count+=1
        print("consonent=",count)
e=input("enter a string: ")
count=0
for ch in e:
    count+=1
    print("string=",count)
f=input("enter a string: ")
ans=""
for ch in f:
    if 'a'<= ch <='z':
        ans+= chr(ord(ch)-32)
        
    
print(ans) '''
g=input("enter a string: ")
ans=""
for ch in g:
    if 'A'<= ch <='Z':
        ans+=chr(ord(ch)+32)

print(ans)
























    
