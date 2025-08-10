n=int(input("enter your decimal number"))
e=n%2
c=int (n/2)
print("e=",e)
print("c=",c)
while n>1:
    print(str(n%2))
    n=int(n/2)
