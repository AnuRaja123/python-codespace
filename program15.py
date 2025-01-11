ch=input("Enter a charater:")
if(ch>='o'and ch<='a'):
    print("it is a digit")
elif(ch.isupper()):
    print("it is a uppercase charater")
elif(ch.islower()):
    print("it is a lowercase charater")
else:
    print("it is a special charater")
