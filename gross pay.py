name=input("enter the employee\'s name:")
id_number=input("enter the employee\'s id:")
position=input("enter the employee\'sposition:")
monthly_salary=float(input("enter the employee\'s monthly salary:"))
employee=(name,id_number,position,monthly_salary)
gross_pay=employee[3]*12
pf=gross_pay*0.1
net_pay=gross_pay-pf
print("\n\n******EMPLOYEE PAYROLL*******")
print("name:",employee[0])
print("id:",employee[1])
print("position:",employee[2])
print("month salary:",employee[3])
print("gross pay:",gross_pay)
print("pf:",pf)
print("net pay:",net_pay)
print("*******************")