day_of_week= input("Enter the day : ").lower()

if day_of_week == "sunday" or day_of_week== "Saturday":
    print("i will learn live devops : ")
else:
    print("i will learn any thing : ")

num1= int(input("Enter  first number : "))
num2= int(input("Enter  second number : "))


choise = input("Enter the opration: options(+,-,*,/,%) ")
    
if choise=="+":
    print("You choose Addition optration")
    sum_of_number= num1+num2
    print("Sum of two is : ",sum_of_number)
elif choise=="-":
    print("You choose Subtraction opreation")
    diff_of_num=num1-num2
    print("diff the two number is : ",diff_of_num)
elif choise=="*":
    print("You choose multiplication opreation")
    multiple_of_num= num1*num2
    print("multiple of two number is : ",multiple_of_num)
elif choise=="/":
    print("You choose division opreation")
    div_of_num = num2/num1
    print("div of two number is : ",div_of_num)
elif choise=="%":
    print("You choose remainder opreation")    
    mod_of_number = num2%num1
    print("mod of two number is : ",mod_of_number)        

