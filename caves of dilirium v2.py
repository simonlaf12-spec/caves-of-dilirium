#to get name
def get_name():
    name = input("Greetings bold explorer, What happens to be your name? \nPlease enter your name:")
    return name.strip().title()
#to give backstory
def intro():
    print ("intro")

player_name = get_name()
Q_1 = input(f"Welcome {player_name}, Have you heard of the Caves of Dilirium? \n(y/n)").strip().lower()
if Q_1 in ("y", "yes"):
  print ("story")
elif Q_1 in ("n", "no"):
 intro() 
else:
    print ("I'm sorry but that is not an option!")

