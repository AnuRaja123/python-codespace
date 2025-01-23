a=500
PIN=1234
chances=3
print("**********WELCOME TO SBI**********")
while chances>=0:
    x=int(input("Enter PIN number:"))
    if x==PIN:
        print("*******login successful*******")
        x=int(input("press1 to continue:"))
        if x==1:
            print('1.check balance')
            print('2.withdraw amount')
            print('3.Exit')
            d=int(input('Enter your choice:'))
            if d==1:
                print('Your Balance is:')
                print(b)
            elif d==2:
                w=int(input('Enter amount to withdraw:'))
                if w<b:
                    print('withdraw successful')
                    b=b-w
                else:
                    print('insufficent funds')
            else:
                    print('successfully logged out')
        else:
             print('Invalid password')
             chances=chances-1
             if chances==0:
                 print('Account Blocked*')
                 break       
        
    




