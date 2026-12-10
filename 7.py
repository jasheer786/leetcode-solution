n=int(input("enter the number:"))
m=[]
b=0
a=0
for i in range(0,n,1):
     a=int(input("enter the roll no:"))
     m.append(a)
t=int(input("enter the target:"))
for i in range(n):
     if (m[i]==t):
         print("found")
         b+=1
         break
if(b==0):
    print("found not found")
