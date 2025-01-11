a=int(input("Enter the value of side1:"))
b=int(input("Enter the value of side2:"))
c=int(input("Enter the value of side3:"))
if(a==b and b==c and c==a):
    print("equilater triangle")
elif(a==b and b==c or a==b and a==c):
    print("isosceles triangle")
else:
    print("scalene triangle")