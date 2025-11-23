Fbgl = float(input("Enter the fasting blood glucose level(mg/dL): "))
HA1c = float(input("Enter the Hemoglobin A1c Level : "))

condition_phrases = {}

condition_phrases["Normal"] = 0
condition_phrases["High Risk"] = 1
condition_phrases["Diabetic"] = 2

condition2 = 0
condition1 = 0

if Fbgl > 0 and HA1c > 0:
    if Fbgl < 100:
        condition1 = condition_phrases["Normal"]
    if Fbgl > 100 and Fbgl < 125:
        condition1 = condition_phrases["High Risk"]
    if Fbgl > 125:
        condition1 = condition_phrases["Diabetic"]
    if HA1c < 5.7:
        condition2 = condition_phrases["Normal"]
    if HA1c > 5.7 and HA1c < 6.4:
        condition2 = condition_phrases["High Risk"]
    if HA1c > 6.4:
        condition2 = condition_phrases["Diabetic"]
else:
    print("Incorrect input!")

Diff = condition2 - condition1
if Diff == 0:
    if condition1 == 0:
        print("The patient's condition is Normal")
    if condition1 == 1:
        print("The patient's condition is High Risk")
    if condition1 == 2:
        print("The patient's condition is Diabetic")

if Diff > 0:
    if Diff == 1:
        if condition1 == 0:
            print("The patient's condition is High Risk")
        if condition1 == 1:
            print("The patient's condition is Diabetic")
    elif Diff == 2:
        print("The patient's condition is Diabetic")

if Diff < 0:
    if Diff == -1:
        if condition2 == 0:
            print("The patient's condition is High Risk")
        if condition2 == 1:
            print("The patient's condition is Diabetic")
    else:
        print("The patient's condition is Diabetic")
        
