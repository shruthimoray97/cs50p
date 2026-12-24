while True:
    n=int(input("What is n? "))
    if n>0:
        print(n*n)
        continue
    else:
        break
students=["harry","Ron"]
houses={
    "harry":"gryffindor",
    "draco":"slytherin"
}
for student in houses:
    print(student,houses[student])
print(students[1])
print(houses["harry"])
def main():
    print_square(3)

#smake and camel
name=input("Camel name: ")
snake=""
for letter in name:
    if letter.isupper():
        snake = snake +"_"+ letter.lower()
    else:
        snake= snake + letter 
print(snake)
#coke machine
am =50
due=0
while am>0 :
    print("Amount due= ",am)
    coin = int(input("Insert coin: "))
    if coin in[10,25,5]:
        am = am-coin
print("Change owed: ",-am)

##removing vowels
a=input("Input: ")
for i in a:
    a=a.lower()
    match i:
        case "a":
            a=a.replace(i,"") ## Works only fpr few cases Eg:doesnt work for CS50
        case "e":
            a=a.replace(i,"")
        case "i":
            a=a.replace(i,"")
        case "o":
            a=a.replace(i,"")
        case "u":
            a=a.replace(i,"")
        case _:
            pass
print("Output:",a.capitalize().strip())


inp=input("Input: ")
result=""
for letter in inp:
    if letter.lower() not in "aeiou":
        result = result+letter
print("Output: "+result)

##checking license plate
def main():
    pla=input("Plate:")
    if is_valid(pla):
        print("Valid")
    else:
        print("Invalid")
def is_valid(s):
    if not 2<=len(s)<=6:
        return False
    if not s[:2].isalpha():
        return False
    if not s.isalnum():
        return False
   
    for i in range(len(s)):
        if s[i].isdigit():
            if s[i]=="0":
                return False
            if not s[i:].isdigit():
                return False
            break
    return True
main() 
fruit=input("Fruit:").strip().lower()
cal={
    "apple" : 130,
    "banana" : 110,
    "strawberries" : 128,
    "mango" : 122
}

if fruit in cal:
    print(f"Calories: {cal[fruit]}")