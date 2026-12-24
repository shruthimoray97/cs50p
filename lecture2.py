'''ans = input("What is the answer to the Great Question of life, The Universe, and Everything?").lower()
if ans=="42":
    print("yes")
elif ans=="forty two":
    print("yes")
elif ans=="forty-two":
    print("yes")
else:
    print("Wrong ans")
    

#Startswith
greet=input("Enter your greetings: ").lower().strip()
if greet.startswith("hello"):
    print("0$")
elif greet.startswith("h"):
    print("20$")
else:
    print("100$")

#endswith
file=input("Enter the file name: ").lower()
if file.endswith(".gif"):
    print("image/gif")
elif file.endswith(".jpg"):
    print("image/jpg")
elif file.endswith(".txt"):
    print("text file")
else:
    print("no specified file type") 

#Expression split
x, y, z =input("Expression: ").split(" ")
result = None
x= float(x)
z =float(z)
if y=="+":
    result= x+z
elif y=="-":
    result= x-z
elif y=="*":
    result= x*z
elif y=="/":
    if z==0:
        print("Zero divison error")
    else:
        result= x/z
else:
    pass
    
if result is None:
    print("invalid")
else:
    print(f"{result:.1f}")'''

##time say
def main():
    time= convert(input("time: "))
    if 7 <= time <= 8:
        print("breakfast time")
    elif 12 <= time <= 13:
        print("lunch time")
    elif 18 <= time <= 19:
        print("dinner time")

def convert(num):
   hours, mins=num.split(":")
   return int(hours)+ int(mins)/60
if __name__=="__main__":
    main()
