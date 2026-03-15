import random
while True:
    print("————————Menu——————————")
    print("1. Calculator")
    print("2. Maths quiz")
    print("3. BMI calculator")
    print("4. Exit")
    choice=input("Choose an option: ").lower()

    #————————Calculator——————————
    if choice=="calculator" or choice=="1":
        while True:
            print("————————Calculator——————————")
            operation=input("Operation: ").lower()
            try:
                first_num=float(input("Enter the first number: "))
                sec_num=float(input("Enter the second number: "))
            except:
                print("Invalid input! Please enter a valid number.")
                continue
            if operation=="addition" or operation=="+":
                result=first_num+sec_num
                print("Result=",result)
            elif operation=="subtraction" or operation=="-":
                result=first_num-sec_num
                print("Result=",result)
            elif operation=="multiplication" or operation=="*":
                result=first_num*sec_num
                print("Result=",result)
            elif operation=="division" or operation=="/":
                if sec_num==0:
                    print("Cannot divide")
                else:
                    result=first_num/sec_num
                    print("Result=",result)
            else:
                print("Error")
            again=input("Do you want to use calculator again?").lower()
            if again=="yes" or again=="y":
                continue
            else:
                print("Calculator closed, thanks for using.")
                break

    #——————————Maths quiz——————————
    elif choice=="maths quiz" or choice=="2":
        score=0
        while True:
            print("——————————Maths Quiz——————————")
            num1 = random.randint(1,10)
            num2 = random.randint(1,10)
            op= random.choice(["+", "-", "*", "/"])
            if op == "+":
                correct = num1 + num2
            elif op == "-":
                correct = num1 - num2
            elif op == "*":
                correct = num1 * num2
            else:
                correct = num1 / num2

            while True:
                try:
                    answer = float(input(f"What is {num1} {op} {num2}? "))
                    break
                except:
                    print("Invalid input! Please enter a valid number.")

                if round(answer, 2) == round(correct, 2):
                   print("Correct!")
                   score+=1
                   print("Score:",score)
                   break
                else:
                   print("Incorrect. Try again.")

            next_question=input("Do you want next question?").lower()

            if next_question== "yes" or next_question=="y":
                continue
            else:
                print("Quiz ended, thanks for using.")
                print("Final score:",score)
                break


    #——————————BMI calculator——————————
    elif choice=="bmi calculator" or choice=="3":
        weight=float(input("Enter the weight(kg):"))
        height=float(input("Enter the height(m):"))
        bmi=weight/(height**2)
        print("Body Mass Index is:",bmi)
        if bmi<18.5:
            print("Underweight")
            break
        elif bmi>=18.5 and bmi<25:
            print("Normal weight")
            break
        else:
            print("Overweight")
            break

    #——————————Exit——————————
    elif choice=="exit" or choice=="4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, please choose 1, 2, 3, or 4.")

