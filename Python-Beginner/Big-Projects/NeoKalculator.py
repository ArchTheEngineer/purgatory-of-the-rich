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
    try: 
        return num1 / num2
    except ZeroDivisionError:
        print(f"{RED}ERROR: CAN'T CALCULATE DIVISION BY ZERO{RESET}")

def power(num1,num2):
    return num1 ** num2

def kalc():
    print()
    while True:
        NumList = []
        for i in range(2):
            num = 0
            while True:
                try:
                    majestic(sentence=GREEN + "Enter Number")
                    num = float(input(RESET + ": "))
                    NumList.append(num)
                    break

                except ValueError:
                    print(RED + "ERROR: ENTER A NUMBER" + RESET)

            
            if i < 1:
                    majestic(GREEN + "Enter Calculation Method")
                    calc = input(": " + RESET)
                    while calc not in ["+", "-", "*", "/", "**"]:
                        print(RED + "ERROR: ENTER A USABLE CALCULATION METHOD" + RESET)
                        majestic(GREEN + "Enter Calculation Method")
                        calc = input(": " + RESET)
            if i < 1 and num == 0 and calc == "/":
                while True:
                    print(RED + "ERROR: CAN'T DIVIDE BY ZERO" + RESET)
                    try:
                        majestic(sentence=GREEN + "Enter Number")
                        num = float(input(RESET + ": "))
                        NumList.append(num)
                        break
                    
                    except ValueError:
                        print(RED + "ERROR: ENTER A NUMBER" + RESET)
                    except ZeroDivisionError:
                        print(RED + "ERROR: CAN'T CALCULATION DIVISION BY ZERO" + RESET)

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