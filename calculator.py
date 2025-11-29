print('select opreation')
print('1.addtion')
print('2.subtration')
print('3.multiplication')
print('4.divide')

choice = int(input("enter your choice(1,2,3,4:)"))

num1 =int(input("enter the first number"))
num2 =int(input("enter the second number"))

if choice==1:
 print("addtion", num1+num2)
elif choice==2:
 print("subtration",num1-num2)
elif choice==3:
 print("multiplication",num1*num2)
elif choice==4:
 print("divide",num1/num2) 
else:
 print("invalid number")