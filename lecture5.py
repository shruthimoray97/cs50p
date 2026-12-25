import emoji
from pyfiglet import Figlet
import sys
import random
import inflect
import requests

#emoji
emo=input("Input: ")
print("Output: "+ emoji.emojize(emo))



#figlet
figlet= Figlet()
fonts= figlet.getFonts()
if len(sys.argv)==1:
    font=random.choice(fonts)
elif len(sys.argv) == 3 and sys.argv[1] in ["-f", "--font"] and sys.argv[2] in fonts:
    font = sys.argv[2]
else:
    sys.exit("Invalid")

fig=input("Input:")
figlet.setFont(font=font)
print("Output: "+figlet.renderText(fig))


#aideu
p= inflect.engine()
names=[]
while True:
    try:
        name=input("Name: ")
        names.append(name)
    except EOFError:
        print()
        break
print("Adieu, adieu, to "+p.join(names))



#guess game
while True:
    try:
        level=int(input("Level: "))
        if level>0:
            break
    except ValueError:
        pass

num=random.randint(1,level)

while True:
    try:
        guess=int(input("Guess: "))
        if guess<1:
            continue
        elif guess>num:
            print("Too Large!")
        elif guess<num:
            print("Too less!")
        else:
            print("Right")
            break
    except ValueError:
        pass
      

def main():
    level=get_level()
    score=0
    for _ in range(10):
        x=generate_integer(level)
        y=generate_integer(level)
        ans= x+y
        tries=0
        while tries<3:
            try:
                answer=int(input(f"{x} + {y} = "))
                if answer == ans:
                    score+=1
                    break
            except ValueError:
                pass
            print("EEE")
            tries+=1
        if tries == 3:
            print(f"{x} + {y} = {ans}")
    print("Score:",score)
            


def get_level():
    while True:
        try:
            level=int(input("Level: "))
            if level in [1,2,3]:
                return level
        except ValueError:
            pass
def generate_integer(level):
    if level==1:
        return random.randint(0,9)
    elif level==2:
        return random.randint(10,99)
    else:
        return random.randint(100,999)
if __name__=="__main__":
    main()
    

    
#bitcoin
if len(sys.argv)!=2:
    sys.exit("Missing command-line argument")

try:
    n=float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

try:
    response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=YOUR_KEY_HERE")
    data = response.json()
    print(data)
    price = float(data["data"]["priceUsd"])
except requests.RequestException:
    sys.exit("Could not reach the given API")

amount = price*n
print(f"${amount:,.4f}")