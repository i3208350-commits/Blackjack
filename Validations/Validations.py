

def choice():
     while True:
        choice=input("Draw or stand? [d/s]:").lower().split()
        if choice=="d" or "s":
            
            return choice


def examination(total):
    if total<=21:
        return True
    print("Disqualified")
    return False

def victory_check(total,total_computer):
    if total>total_computer:
        return "Your"
    if total_computer>total:
        return "computer"   

def a(hand,total):
    total=0
    for i in hand:
        for v,k in i.items():
            if v!= "A":
               total+=k
               
            if "A" == v:
                if total+11<=21:
                    total+=11
                else:
                    total+=1
                
    return hand,total

            
    