
import Validations.Validations as v
import random
def creating_package():
    package_ready=[]
    # shapes=["Heart","Diamond"," Club","Spade"]
    package=[{"2":2},{"3":3},{"4":4}, {"5":5}, {"6":6}, {"7":7}, {"8":8}, {"9":9}, {"10":10}, {" K":10}, {"Q":10}, {"J":10}, {"A":11}]
    for i in range(4):
        for k in package:
            package_ready.append(k)
    
    return(package_ready)

def drawing_cards(package_ready):
    random.shuffle(package_ready)
    your=[]
    computer=[]
    your.append(package_ready.pop(0))
    your.append(package_ready.pop(0))
    computer.append(package_ready.pop(0))
    computer.append(package_ready.pop(0))
    print(your)
    total=0
    total_computer=0
    for i in your:
        for k in i.values():
            total+= k
            
    for i in computer:
        for k in i.values():
            total_computer+= k
            
    
    print(f" Your cards are: {your} The value of the cards: {total}")
    return your,total,computer,total_computer



def hit_or_stop(package_ready,your,total):
    while True:
        choice=v.choice()
        
        if choice[0] =="s":
            
            
            return your,total
        elif choice[0]=="d":
            print("Draws another card")
            your.append(package_ready.pop(0))
            total=0
            
            for i in your:
                for k in i.values():
                    total+= k
                   
            print(f" Your cards are: {your[-1]} The value of the cards: {total}")
            your,total= v.a(your,total)
            if  not v.examination(total):
                print ("You lost! You're over 21.")

            return  your,total

        

def hit_computer(package_ready,computer,total_computer):
    while True:
        if total_computer>=18:
            print (f" computer cards are: {computer} The value of the cards: {total_computer}")
            return computer,total_computer
        elif total_computer<18:
            print (f" computer cards are: {computer} The value of the cards: {total_computer}")
            computer.append(package_ready.pop(0))
            computer,total_computer=v.a(computer,total_computer)
            total_computer=0
            for i in computer:
                for k in i.values():
                    total_computer+= k
                   
            print(f" computer cards are: {computer[-1]} The value of the cards: {total_computer}")
            



def printi(total,total_computer):
    victory=v.victory_check(total,total_computer)
    if victory==None:
        victory=="draw"
    print(f"The winner of the game is:  {victory}")

