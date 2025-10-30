name = (input("enter your name \n"))
category = (input("enter your category(A/B/C) \n"))
daysworked=int((input("enter days worked \n")))
match category:
    case "A":
        if daysworked == 25:
            wage = 25 * 900
            print("Wage = ",wage)
        elif daysworked < 25:
            wage = 750 * (25-daysworked)
            print("Wage = ",wage)
        elif daysworked > 25:
            wage1 = 25 * 900
            wage2 = (daysworked - 25) * 1500
            wage = wage1 + wage2
            print("Wage = ",wage)
    case "B":
        if daysworked == 25:
            wage = 25 * 600
            print("Wage = ",wage)
        elif daysworked <25:
            wage = 450 * (25-daysworked)
            print("Wage = ",wage)
        elif daysworked > 25:
            wage1 = 25 * 600
            wage2 = (daysworked - 25) * 1200
            wage = wage1 + wage2
            print("Wage = ",wage)
    case "C":
        if daysworked == 25:
            wage = 25 * 200
            print("Wage = ",wage)
        elif daysworked <25:
            wage = 100 * (25-daysworked)
            print("Wage = ",wage)
        elif daysworked > 25:
            wage1 = 25 * 200
            wage2 = (daysworked - 25) * 900
            wage = wage1 + wage2
            print("Wage = ",wage)

