n=int(input("enter the elements:"))
even=0
odd=0
for i in range(n):
    x=int(input("enter the number:"))
    if x%2==0:
        even+=1
    else:
        odd+=1
print("Odd:",odd)
print("even:",even)
