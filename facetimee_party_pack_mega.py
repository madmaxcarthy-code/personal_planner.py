import random
import time
from random import choice
#------ PLAYER NAME --------
player_name = ""
roasts = ["That was... a bald life choice.", "Confidence was high. Accuracy was not.", "You really commited to that answer.", "I respect the effort, emotionally.", "I'm watching you right now!"]

def random_roast():
    print("\n ROAST")
    print(random_roast())

#------ SCOREBOARD FILE-------
SCORE_FILE = "score.txt"
def load_screen():
    try:
        with open(SCORE_FILE, "r") as f:
            return int(f.read())
    except:
        return 0

def save_score(score):
    with open(SCORE_FILE, "w") as f:
        f.write(str(score))

score = load_screen()

#-------- INTRO ----------
print("WELCOME TO THE FACETIME PARTY PACK")
time.sleep(1)
print("Built by Carthy Milondo")
time.sleep(1)
print("Current Score:", score)
print("_" * 40)
 #------- MAIN MEN U--------
def main_menu():
     print("\nChoose a game:")
     print("1 Mind Reader")
     print("2. Guess the Number")
     print("3. Truth or Dare")
     print("4. Personality Test (Weird Edition)")
     print("View Score")
     print("Fake Security Scan")
     print("Exit")


 #--------- GAMES ---------
def mind_reader():
     global score
     print("\n MIND READER")
     print("Think of a number between 1 and 10.")
     input("Press Enter when ready...")
     print("Multiply it by 2.")
     input("Press Enter...")
     print("Add 6.")
     input("Press Enter...")
     print("Divide by 2.")
     input("Press Enter...")
     print("Subtract your original number.")
     input("Press Enter...")
     print("Your number is 3")
     score += 5
     save_score(score)
     print("score +5")

def guess_game():
    global score
    secret = random.randint(1, 5)
    print("\n GUESS THE NUMBER")
    guess = int(input("Guess a number (1-5): "))
    if guess == secret:
        print("Correct!")
        score += 10
    else:
        print("Wrong. It was", secret)
        score -= 5
    save_score(score)
    print("Current Score:", score)

def truth_or_dare():
    global score
    print("\n TRUTH OR DARE")
    choice = input("Truth or Dare? ").lower()
    if choice == "truth":
        truths = ["what's something you pretend doesn't bother you?", "What's your worst procrastination habit?", "Who do you text the most?"]
        print(random.choice(truths))
        score += 3
    elif choice == "dare":
        dares = ["Send a text: 'I'm learning Python'", "Change your FaceTime background to something chaotic.", "Say 'I respect Python' out loud.",]
        print(random.choice(dares))
        score += 5
    else:
        print("You broke the rules.")
        score -= 2
    save_score(score)

def personality_test():
    global score
    print("\n PERSONALITY TEST: UNHINGED EDITION")
    points = 0

    q1 = input("Do you sleep before midnight? (yes/no): ")
    q2 = input("Do you start assignments early? (yes/no): ")
    q3 = input("Do you drink coffe or energy drinks? (yes/no): ")
    q4 = input("Do you say 'I got time' often? (yes/no): ")
    q5 = input("Are you afraid of cats? (yes/no): ")

    answers = [q1, q2, q3, q4, q5]
    for a in answers:
        if a == "yes":
            points += 1
    print("\nAnalyzing your personality...")
    time.sleep(2)

    if points == 5:
        print("you are suspiciously put together.")
    elif points == 4:
        print("You function well but at a cost.")
    elif points == 3:
        print("You live in a controlled chaos.")
    elif points == 2:
        print("You Survive on vibes and deadline.")
    elif points ==  1:
        print("You are one inconvenience away from losing it.")
    else:
        print("You are powered by hope alone.")

    score += points
    save_score(score)
    print("score +" + str(points))

def fake_hack_scan():
    global score
    print("\n CYBERSECURITY SCAN INITIATED")
    time.sleep(1)

    print("Connecting to device...")
    time.sleep(1)

    print("Bypassing imaginary firewall...")
    time.sleep(1)

    print("Decrypting vibes...")
    time.sleep(1)

    print("Analyzing digital footprint...")
    time.sleep(2)

    results = ["Result: Device secure. But your passwords are emotionally weak.","Result: You reuse passwords. Be honest.", "Result: 37 tabs open. System stability questionable.", "Result: High intelligence. Low sleep detected.", "Result: Chaotic Neutral energy confirmed."]

    print("\n" + random.choice(results))

    score += 7
    save_score(score)
    print("Score +7")


#---------- GAME LOOP ----------
while True:
    main_menu()
    choice = input("Select an option: ")

    if choice == "1":
        mind_reader()
    elif choice == "2":
        guess_game()
    elif choice == "3":
        truth_or_dare()
    elif choice == "4":
        personality_test()
    elif choice == "5":
        print("Thanks for playing! Final Score", score)
        break
    else:
        print("Invalid choice.")


