name=input('Enter the employe\'s name:')
id_number=input("Enter the employee\'s ID:")
position=input("enter the employee\'s position:")
monthly_salary=float(input('Enter the employee\'s monthly salary:'))
employee=(name,id_number,position,monthly_salary)
gross_pay=employee[3]*12
pf=gross_pay*0.1
net_pay=gross_pay - pf
print("\n\n**************EMPLOYEE PAYROLL******************")
print("NAME:",employee[0])
print("ID:",employee[1])
print("position:",employee[2])
print("monthly_salary:",employee[3])
print("grosspay:",gross_pay)
print("PF:",pf)
print("netpay:",net_pay)
print("**********************************")
