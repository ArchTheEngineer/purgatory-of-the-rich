import time as t

RED = "\033[31m"
GREEN = "\033[32m"
CYAN = "\033[36m"
RESET = "\033[0m"

def majestic(sentence):
    sentence = list(sentence)
    for i in sentence:
        print(i, end= "", flush=True)
        t.sleep(0.045)

def add(num1,num2):
    return num1 + num2

def sub(num1,num2):
    return num1 - num2

def multi(num1,num2):
    return num1 * num2

def div(num1,num2):
    return num1 / num2

def power(num1,num2):
    return num1 ** num2

def kalc():
    while True:
        NumList = []
        for i in range(2):
            majestic(sentence=GREEN + "Enter Number")
            num = float(input(RESET + ": "))
            NumList.append(num)
            if i < 1:
                majestic(GREEN + "Enter Calculation Method")
                calc = input(": " + RESET)
                while calc != "+" and calc != "-" and calc != "*" and calc != "/" and calc != "**":
                    print("ERROR: NOT A USABLE CALCULATION METHOD ENTERED!!!")
                    majestic("Enter Calculation Method")
                    calc = input(": ")
        match calc:
            case "+":
                print()
                majestic(f"{NumList[0]} + {NumList[1]} = {CYAN}{add(num1=NumList[0], num2=NumList[1])}")
                print()

            case "-":
                print()
                majestic(f"{NumList[0]} - {NumList[1]} = {CYAN}{sub(num1=NumList[0], num2=NumList[1])}")
                print()

            case "*":
                print()
                majestic(f"{NumList[0]} * {NumList[1]} = {CYAN}{multi(num1=NumList[0], num2=NumList[1])}")
                print()
                
            case "/":
                print()
                majestic(f"{NumList[0]} / {NumList[1]} = {CYAN}{div(num1=NumList[0], num2=NumList[1])}")
                print()

            case "**":
                print()
                majestic(f"{NumList[0]} ** {NumList[1]} = {CYAN}{power(num1=NumList[0], num2=NumList[1])}")
                print()
        t.sleep(0.35)






kalc()