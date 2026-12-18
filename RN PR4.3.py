a=int(input("Enter your First sub marks:"))
b=int(input("Enter your Second sub marks:"))
c=int(input("Enter your Third sub marks:"))
d=int(input("Enter your Fourth sub marks:"))
e=int(input("Enter your Fifth sub marks:"))
total=a+b+c+d+e
per=(total/250)*100

if(per>90):
    print("A Grade",per)
elif(per<80):
    print("B",per)
elif(per<70):
    print("C",per)
else:
    print("D",per)
    
    
