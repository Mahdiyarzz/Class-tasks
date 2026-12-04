age = int(input("Enter your age: "))
monthly_income = int(input("Enter your monthly income: "))
if age >= 18 :
    print("age is ok")
else:
    print("age is low")
if monthly_income >=20000000  :
    print("monthly income is ok")
else:
    print("monthly income is low")
if age >= 18 and monthly_income >= 20000000 :
    work_experience = int(input("Enter your work experience: "))
    if work_experience >=2 :
        print("work experience is ok")
    else :
        print("work experience is low")