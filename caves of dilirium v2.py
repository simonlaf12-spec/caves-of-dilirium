import sys
#to get name
def get_name():
    name = input("Greetings bold explorer, What happens to be your name? \nPlease enter your name:")
    return name.strip().title()
#to give backstory
def intro():
    #TODO: make intro story give backstory and stuff, explain how to play
    print ("intro")
# first scene
def smithy_sendoff():
   
   T_1 = input (f"Well {player_name}, you don't seem to need my help. I must be on my way for the forge is now hot, I must cast that pickax now. \n(Press Enter)")
   T_2 = input ("The Caves of Dilirium are that way. I wish you luck, And I would offer you some supplies but every time I never get them back! \n(Press Enter)")
   T_3 = input ("Wait, if you can get some of my stuff back from the caves, you can keep some of it. \nI think if you go left there should be some of it. \n(Press Enter)")
   Q_2 = input ("Do you want to take the side quest from the smithy? \n(y/n)").strip().lower()
   if Q_2 in ("y", "yes"):
      T_4 = input ("Thanks for trying to help with my bad decisions, Good luck in the caves! \n(Press Enter)")
      T_15 = input ("'The caves are that way, good luck!'\n(Press Enter)")
   elif Q_2 in ("n", "no"):
      T_5 = input ("You! \nYou!\nNobody has ever refused me!, you shall pay!\n(Press Enter)")
      T_6 = input ("You black out.\n(Press Enter)")
      Q_3 = input ("You wake up in a small white room, there is a person cleaning the room \nWhat do you ask them?\n(1) Where am I?\n(2) What happend to me?\n(3) Who are you?\n Please enter the number you want or press enter to continue.").strip()
      if Q_3 == "1":
        T_7 = input ("You are in the infermary dear.\n(Press Enter)")  
        Q_4 = input ("What do you ask them?\n(1) How long have I been here?\n(2) What happend to me?\n (3)Who are you?\n Please enter the number you want.").strip()
        if Q_4 == "1":
         T_10 = input ("You've been hear for around 2 days\n(Press Enter)")
        elif Q_4 == "2":
         T_11 = input ("The Smithy has anger issuses, he hit you with a straight punch to the face, dropped you right to the ground.\n(Press Enter)")
        elif Q_4 == "3":
         T_12 = input ("I am a nurse, I've been taking care of you.\n(Press Enter)")
        else:
         T_15 = input ("You decide to get up and continue to the caves of dilirium. \nAs you start to get up the nurse comes over and gently pushes you back down\n'You aren't in any condition to continue your avdenture.' \nGAME OVER, your constitution sucks!")
         sys.exit()
      elif Q_3 == "2":
        T_8 = input ("The Smithy has anger issuses, he hit you with a straight punch to the face, dropped you right to the ground.\n(Press Enter)")
        Q_5 = input ("What do you ask them?\n(1) Where am I?\n (2)Who are you?\n Please enter the number you want.").strip()
        if Q_5 == "1":
             T_13 = input ("You are in the infermary dear.\n(Press Enter)")
        elif Q_5 == "2":
             T_14 = input ("I am a nurse, and I've been taking care of you.\n(Press Enter)")
      elif Q_3 == "3":
         T_9 = input ("I am a nurse, I've been taking care of you.\n(Press Enter)")
      else:
         print ("GAME OVER, your constitution sucks!")
         sys.exit()
# entering the caves
def enter_caves():
    T_16 = input ("You walk towards The Caves of Dilirium, the town fades away and it seems as if The Caves are alive, eating away everything around them. \n(Press Enter)")
    Q_5 = input ("You have a realy bad feeling about The Caves of Dilirium, you think about turning back and going home \n do you want to continue into The Caves? \n(y/n)").strip().lower()
    if Q_5 in ("y", "yes"):
      T_17 = input ("You decide to enter The Caves of Dilirium \n(Press Enter)")
    elif Q_5 in ("n", "no"):
      T_18 = input ("You decide the you don't have the guts for the adventure \n(Press Enter)") 
      home()
# heading home and small story
def home():
   #TODO: make home story, come home from caves and does stuff
   T_19 = input ("You start to walk away from The Caves of Dilirium, you feel a waves of relief as you walk away, but that feeling is quickly replaced by regret \n(Press Enter)")
   T_20 = input ("Your head drops as you think about all the people you failed, everyone who helped you, and everyone who counted on you. \n(Press Enter)")
   Q_6 = input ("You think about turning around and taking your destiny by the horns, but you have a realy bad feeling about The Caves of Dilirium. \nAre you going to turn back? \n(y/n)").strip().lower()
   if Q_6 in ("y", "yes"):
      T_21 = input ("You turn around and head back to The Caves of Dilirium \n(Press Enter)")
      T_22 = input ("Your feelings about this place continue to worssen as you get closer. \n(Press Enter)")
      T_23 = input ("the bushes nearby look a bit weird, but you don't think about it as The Caves seem to take over your mind, drawing you in. \n(Press Enter)")
      T_24 = input ("Suddenly the bushes move and you see a pair of robbers jump from the bushes, let your body refuses to act, you keep walking towards The Caves of Dilirium \n(Press Enter)")
      T_25 = input ("The robbers take a bludgeon and you are entierly defenceless as they beat you to death. \nGAME OVER, Follow your heart, and you would be home, not dead!")
   elif Q_6 in ("n", "no"):
      T_26 = input ("You shake your head and the fog that The Caves of Dilirium placed over your mind lifts, you manage to continue walking towards your home. \n(Press Enter)")

   sys.exit()
def in_caves():
   #TODO: make this
   print ("make in caves")
# main story
def story():
   smithy_sendoff()
   enter_caves()
   in_caves()

player_name = get_name()

Q_1 = input(f"Welcome {player_name}, Have you heard of the Caves of Dilirium? \n(y/n)").strip().lower()
if Q_1 in ("y", "yes"):
  story()
elif Q_1 in ("n", "no"):
    intro()
    story()
else:
    print ("I'm sorry but that is not an option!")
