import time as t
import random as r

RED = "\033[31m"
GREEN = "\033[32m"
CYAN = "\033[36m"
RESET = "\033[0m"

def majestic(sentence):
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
        majestic(f"(Enter 9 To Quit At The Calculation Method Part)")
        print()
        NumList = []
        for i in range(2):
            num = 0
            try:
                majestic(sentence=GREEN + "Enter Number")
                num = float(input(RESET + ": "))
                NumList.append(num)
            except ValueError:
                print(RED + "ERROR: ENTER A NUMBER" + RESET)

            if i < 1:
                majestic(GREEN + "Enter Calculation Method")
                calc = input(": " + RESET).upper()
                # the quit loop
                if calc == "9":
                    break
                while calc not in ["+", "-", "*", "/", "**","9"]:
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
                        if calc == "/" and NumList[1] == 0:
                            print(RED + "ERROR: CAN'T DIVIDE BY ZERO" + RESET)
                            continue

        match calc:
            case "+":
                print()
                majestic(f"{NumList[0]} {CYAN}+{RESET} {NumList[1]} ={RESET} {CYAN}{add(num1=NumList[0], num2=NumList[1])}{RESET}")
                print()

            case "-":
                print()
                majestic(f"{NumList[0]} {CYAN}-{RESET} {NumList[1]} ={RESET} {CYAN}{sub(num1=NumList[0], num2=NumList[1])}{RESET}")
                print()

            case "*":
                print()
                majestic(f"{NumList[0]} {CYAN}*{RESET} {NumList[1]} ={RESET} {CYAN}{multi(num1=NumList[0], num2=NumList[1])}{RESET}")
                print()
                
            case "/":
                print()
                majestic(f"{NumList[0]} {CYAN}/{RESET} {NumList[1]} ={RESET} {CYAN}{div(num1=NumList[0], num2=NumList[1])}{RESET}")
                print()

            case "**":
                print()
                majestic(f"{NumList[0]} {CYAN}**{RESET} {NumList[1]} {CYAN}={RESET} {CYAN}{power(num1=NumList[0], num2=NumList[1])}{RESET}")
                print()
            case "9":
                break



                


def Quiz(quizNum1, quizNum2, quizCalc, Ans):
    match quizCalc:
        case "+":
            if quizNum1 + quizNum2 == Ans:
                print("CORRECT!")
            else:
                print("FALSE!")
        case "-":
            if quizNum1 - quizNum2 == Ans:
                print("CORRECT!")
            else:
                print("FALSE!")
        case "*":
            if quizNum1 * quizNum2 == Ans:
                print("CORRECT!")
            else:
                print("FALSE!")
        case "/":
            if quizNum1 / quizNum2 == Ans:
                print("CORRECT!")
            else:
                print("FALSE!")
        case "**":
            if quizNum1 ** quizNum2 == Ans:
                print("CORRECT!")
            else:
                print("FALSE!")

# The code itself
while True:
    print(GREEN)
    print(f" ______________________________")
    print(f"|             MENU             |")
    print(f"|                              |")
    print(f"| 1) Calculator                |")
    print(f"| 2) Quiz                      |")
    print(f"| 3) Quit                      |")
    print("|______________________________|")
    print(RESET)
    try:
        majestic(f"Enter The Option {CYAN}You{RESET} Want To Use")
        option = int(input((": ")))
        match option:
            case 3:
                break
            case 2:
                while True:
                    quizNum1 = r.randrange(1,1001)
                    quizNum2 = r.randrange(1,quizNum1)
                    quizCalc = ["+", "-", "*", "/", "**"]
                    listList = int(r.randrange(0,5))
                    quizCalc = quizCalc[listList]
                    majestic(f"{quizNum1:.0f} {CYAN + quizCalc} {RESET}{quizNum2:.0f}")
                    Answer = input(F" {CYAN}= {RESET}").capitalize()
                    if Answer == "Q":
                        break
                    else:
                        Answer = float(Answer)
                    Quiz(quizNum1=quizNum1,quizNum2=quizNum2,quizCalc=quizCalc, Ans=Answer)
            case 1:
                kalc()
    except ValueError:
        print(f"{RED}ERROR: ENTER ONE OF THE OPTIONS!!!{RESET}")