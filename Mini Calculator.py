def main():
    calculator = "===========WELCOME==========="
    print(calculator)
    problem = input("WHAT DO U WANNA CALCULATE🙂: ")
    try:
        if "+" in problem:
            problem = problem.split("+")
            num1 = int(problem[0])
            num2 = int(problem[1])
            add(num1,num2)
        elif "-" in problem:
            problem = problem.split("-")
            num1 = int(problem[0])
            num2 = int(problem[1])
            subtract(num1,num2)
        elif "*" in problem:
            problem = problem.split("*")
            num1 = int(problem[0])
            num2 = int(problem[1])
            multiply(num1,num2)
        elif "/" in problem:
            problem = problem.split("/")
            num1 = int(problem[0])
            num2 = int(problem[1])
            divide(num1,num2)
        else:
           print("enter valid operator")
    except ValueError:
        print("PLEASE ENTER NUMBER!🙂")
    except ZeroDivisionError:
        print("CAN'T DIVIDE BY ZERO🙂")
def add(num1,num2):
    print(num1 + num2,"🙂")
def subtract(num1,num2):
    print(num1 - num2,"🙂")
def multiply(num1,num2):
    print(num1 *num2,"🙂") 
def divide(num1,num2):
    print(num1/num2,"🙂")
main()




   
    
