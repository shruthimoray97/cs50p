def main():
    z= get_f()
    print(f"Fraction: {z}")

def get_f():
    while True:
        try:
            x = int(input("X = "))
            y = int(input("Y = "))
            return x/y
        except ValueError:
            print("Enter only integer values")
        except ZeroDivisionError:
            print("cant divide by zero")
main() 
#anotehr way
def main():
    z = g_f()
    print(f"{z}%")
def g_f():
    try:
        x,y=input("Fraction: ").split("/")
        x=int(x)
        y=int(y)
        if x>y:
            return ValueError
        else:
            return round(x/y * 100)
    except(ValueError,ZeroDivisionError):
        pass
main()

menu={
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
total=0
while True:
    try:
        item=input("Item: ").title()
        if item in menu:
            total = total + menu[item]
            print(f"Total: ${total:.2f}")
    except EOFError:
        print()
        break

grocery={}
while True:
    try:
        item=input().strip().upper()
        if item in grocery:
            grocery[item]+=1
        else:
            grocery[item]=1
    except EOFError:
        break
for item in sorted(grocery):
    print(grocery[item],item)

months=[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
while True:
    date=input("Date: ").strip()
    try:
        if "/" in date:
            month,day,year=date.split("/")
            month=int(month)
            day=int(day)
            year=int(year)
        else:
            name,day,year=date.replace(",","").split(" ")
            month=months.index(name)+1
            day=int(day)
            year=int(year)
        if 1<=month<=12 and 1<=day<=31:
            print(f"{year}-{month:02}-{day:02}")
            break
    except ValueError:
        pass

