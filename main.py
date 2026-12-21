
print("------------------------------------------------------------------------")
print ("Hello !! Let's Get Started......")
print("------------------------------------------------------------------------")
print("")
high_score = 101

play_again = "y"
while play_again == "y":
    difficulty = input(f"Chose your difficulty (Easy/Medium/Hard): ").lower()
    
    if difficulty == "easy":
        max_difficulty = 10

    elif difficulty == "medium":
        max_difficulty = 50

    elif difficulty == "hard":
        max_difficulty = 100


    import random
    n = random.randint(1 , max_difficulty)
    a = -1
    guesses = 0

    #Now we will run the loop for the game 

    while (a != n):
        guesses +=1 
        a = int(input("Chose Your Number: "))

        if (a < 1 or a > max_difficulty):
            print("Please choose a Number Between 1 to", max_difficulty)

        else:
            if (a > n) :
                print("Choose a Lower Number...")
            
            elif (a < n):
                print("Choose a Higher Number...")

    print(f"You have successfully guessed the Number: {n} in {guesses} tries")

    if guesses < high_score:
       high_score = guesses
    print(high_score)

    play_again = input("Do You Want to try Again (Y/N):").lower()

print("")
print("------------------------------------------------------------------------")
print("Thanks For Playing.......")
print(f"Your High Score for the game is: {high_score}")
print("------------------------------------------------------------------------")