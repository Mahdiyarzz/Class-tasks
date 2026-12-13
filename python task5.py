while True:
    try:
        adad_aval = int(input("yek adad vared konid : "))
        break
    except ValueError:
        print("khata ")
while True:
    try:
        amalyat = str(input("amalyat mad nazar ro vared konid : "))
        if amalyat != "+" and amalyat != "-" and amalyat != "*" and amalyat != "/":
            print("fagat +,-,*,/ gabel gabol hastand")
        else:
            break
    except ValueError:
        print("khata ")
while True:
    try:
        adad_dovom = int(input("yek adad vared konid : "))
        break
    except ValueError:
        print("khata ")
z = eval(f"{adad_aval} {amalyat} {adad_dovom}")
if adad_dovom == 0 and amalyat == "/":
    print("adad tagsim bar sefr emkan pazir nist")
else:
    print(z)
