##indoor voice 
say="THIS IS CS50".lower()
inte=int(input("Numebr:"))
print(input("Enter greetings:").lower())
print(say)
print(inte)

## playabck speed
hell=(input("Enter any:")).replace(" ","...")
print(hell)
## face change
greet=(input("Greet: ")).replace(":)","🙂").replace(":(","🙁")
print(greet)

##einstein
mass=int(input("enter mas:"))
c = 300000000
E = mass * pow(c,2)
print("E:" , E)

## tip calc
def main():
    amount= do_to_f((input("enter ampount in dollars: ")))
    tip=per_to_t(input("Enter the tip percenatge: "))

    total = amount*tip
    print(f"Total tip:${total:.2f}")

def do_to_f(amt):
    amt =float(amt.replace("$",""))
    return amt
def per_to_t(per):
    per = int(per.replace("%",""))
    per=per/100
    return per
main()
