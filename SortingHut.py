# The_Sorting_Hat_Quiz
#H/P:

Gryffindor = 0
Ravenclaw = 0
Hufflepuff = 0
Slytherin = 0

#Q1 = int(input("\n\n Do you like Dawn or Dusk? "))
#print ("\n1.Dawn", "\n2.Dusk")
#if Q1 == 1:
#    Gryffindor +=1
#    Ravenclaw +=1
#elif Q1 == 2:
#    Hufflepuff +=1
#    Slytherin +=1
#else:
#    print ("\nWrong input.")

def Q1():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n Do you like Dawn or Dusk?\n1. Dawn\n2. Dusk\n"))
    if choice == 1:
        Gryffindor +=1
        Ravenclaw +=1
    elif choice == 2:
        Hufflepuff +=1
        Slytherin +=1
    else:
        print ("\nWrong input.")
Q1()

def Q2():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n When I'm dead, I want people to remember me as: \n1. The Good\n2. The Great\n3. The Wise\n4. The Bold\n"))
    if choice == 1:
        Hufflepuff +=4
    elif choice == 2:
        Slytherin +=4
    elif choice == 3:
        Ravenclaw +=4
    elif choice == 4:
        Gryffindor +=4
    else:
        print("\nWrong input.")
Q2()

def Q3():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n Which kind of instrument most pleases your ear? \n1. The violin\n2. The trumpet\n3. The piano\n4. The drum\n"))
    if choice == 1:
        Slytherin +=4
    elif choice == 2:
        Hufflepuff +=4
    elif choice == 3:
        Ravenclaw +=4
    elif choice == 4:
        Gryffindor +=4
    else:
        print("\nWrong input.")
Q3()

def Q4():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n You discover a hidden room at Hogwarts. What do you do? \n1. Enter immediately. Who knows what you might discover?\n2. First figure out why it’s hidden and what might be inside\n3. Tell your closest friends and explore it together\n4. Consider whether there’s something valuable or useful inside\n"))
    if choice == 1:
        Gryffindor +=2
    elif choice == 2:
        Ravenclaw +=2
    elif choice == 3:
        Hufflepuff +=2
    elif choice == 4:
        Slytherin +=2
    else:
        print("\nWrong input.")
Q4()

def Q5():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n A professor gives you a difficult assignment with no clear instructions. You… \n1. Start experimenting and figure it out as you go\n2. Research everything before making a move\n3. Ask classmates for ideas and work together\n4. Find the most efficient way to complete it successfully\n"))
    if choice == 1:
        Gryffindor +=2
    elif choice == 2:
        Ravenclaw +=2
    elif choice == 3:
        Hufflepuff +=2
    elif choice == 4:
        Slytherin +=2
    else:
        print("\nWrong input.")
Q5()

def Q6():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n Your friend is being treated unfairly. What is your first instinct? \n1. Step in immediately, even if it gets you into trouble\n2. Understand exactly what happened before acting\n3. Stay beside your friend and make sure they aren't alone\n4. Find the best way to turn the situation in their favor\n"))
    if choice == 1:
        Gryffindor +=2
    elif choice == 2:
        Ravenclaw +=2
    elif choice == 3:
        Hufflepuff +=2
    elif choice == 4:
        Slytherin +=2
    else:
        print("\nWrong input.")
Q6()

def Q7():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n Which compliment would mean the most to you: \n1. You’re incredibly brave\n2. You have an extraordinary mind\n3. I always feel safe with you\n4. You can achieve absolutely anything you set your mind to\n"))
    if choice == 1:
        Gryffindor +=4
    elif choice == 2:
        Ravenclaw +=4
    elif choice == 3:
        Hufflepuff +=4
    elif choice == 4:
        Slytherin +=4
    else:
        print("\nWrong input.")
Q7()

def Q8():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n You have one free evening at Hogwarts. Where are you most likely to be? \n1. Somewhere adventurous — exploring the castle or grounds\n2. In the library, absorbed in something fascinating\n3. In the common room, talking with people you care about\n4. Somewhere working on a personal project or ambition\n"))
    if choice == 1:
        Gryffindor +=3
    elif choice == 2:
        Ravenclaw +=3
    elif choice == 3:
        Hufflepuff +=3
    elif choice == 4:
        Slytherin +=3
    else:
        print("\nWrong input.")
Q8()

def Q9():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n Someone challenges an opinion you strongly believe in. You… \n1. Defend your position confidently\n2. Enjoy the intellectual challenge and examine their arguments\n3. Try to understand why they see things differently\n4. Think about whether their argument could actually benefit you\n"))
    if choice == 1:
        Gryffindor +=1
    elif choice == 2:
        Ravenclaw +=1
    elif choice == 3:
        Hufflepuff +=1
    elif choice == 4:
        Slytherin +=1
    else:
        print("\nWrong input.")
Q9()

def Q10():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n You receive a mysterious letter with no sender. Your reaction? \n1. This could be an adventure\n2. Interesting. There must be a logical explanation\n3. I wonder if someone needs my help\n4. Why was I chosen to receive it?\n"))
    if choice == 1:
        Gryffindor +=4
    elif choice == 2:
        Ravenclaw +=4
    elif choice == 3:
        Hufflepuff +=4
    elif choice == 4:
        Slytherin +=4
    else:
        print("\nWrong input.")
Q10()

def Q11():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n Which quality do you value most in other people? \n1. Courage\n2. Intelligence\n3. Loyalty\n4. Ambition\n"))
    if choice == 1:
        Gryffindor +=1
    elif choice == 2:
        Ravenclaw +=1
    elif choice == 3:
        Hufflepuff +=1
    elif choice == 4:
        Slytherin +=1
    else:
        print("\nWrong input.")
Q11()

def Q12():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n You make a serious mistake. What bothers you most? \n1. That I didn't have the courage to act differently\n2. That I didn't think things through properly\n3. That I may have disappointed someone\n4. That the mistake could interfere with my goals\n"))
    if choice == 1:
        Gryffindor +=2
    elif choice == 2:
        Ravenclaw +=2
    elif choice == 3:
        Hufflepuff +=2
    elif choice == 4:
        Slytherin +=2
    else:
        print("\nWrong input.")
Q12()

def Q13():
    global Gryffindor, Ravenclaw, Hufflepuff, Slytherin

    choice = int(input("\n\n Imagine the Sorting Hat could grant you one quality. Which would you choose? \n1. The courage to face anything\n2. The wisdom to understand anything\n3. The ability to build unbreakable relationships\n4. The determination to accomplish anything\n"))
    if choice == 1:
        Gryffindor +=4
    elif choice == 2:
        Ravenclaw +=4
    elif choice == 3:
        Hufflepuff +=4
    elif choice == 4:
        Slytherin +=4
    else:
        print("\nWrong input.")
Q13()

print("\nGryffindor = ", Gryffindor)
print("Ravenclaw = ", Ravenclaw)
print("Hufflepuff = ", Hufflepuff)
print("Slytherin = ", Slytherin)

if Gryffindor > Ravenclaw and Gryffindor > Hufflepuff and Gryffindor > Slytherin:
    print("\nGryffindor!")
elif Ravenclaw > Gryffindor and Ravenclaw > Hufflepuff and Ravenclaw > Slytherin:
    print("\nRavenclaw!")
elif Hufflepuff > Ravenclaw and Hufflepuff > Gryffindor and Hufflepuff > Slytherin:
    print("\nHufflepuff!")
elif Slytherin > Ravenclaw and Slytherin > Hufflepuff and Slytherin > Gryffindor:
    print("\nSlytherin!")
else:
    print("\nYour result is complicated. Try again!")
