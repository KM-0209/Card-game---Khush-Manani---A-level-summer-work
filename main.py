def authenticate():

    user_pass = { # Dictionary to store pre-set usernames and their corresponding passwords
        "Khush029!": "14coding!",
        "Oliver390!": "16house4!",
        "!54Johns!": "007skid*1",
        "Adam-s-!!": "1!2!3!4!5!",
        "64sharps!": "R64L!ght!",
        "MR.Ev33n!": "428kim-!4"
    }

    while True:
        username = input("Enter your username: ")  # Prompts the user to enter their username
        password = input("Enter your password: ")  # Prompts the user to enter their password

        if len(username) <= 8 or len(password) <= 8:
            print("Username and Password must be greater than 8 characters long. Try again.")
        elif len(username) > 8 and len(password) > 8:
            if username in user_pass and user_pass[username] == password: # Checks if the entered username exists and if the password matches
                print("You can now play the game!")
                return username  # Returns the authenticated username
            else:
                print("Username or Password is incorrect. Try again")
        else:
            print("Username or Password is incorrect. Try again")

print("Player 1, please log in to play the game:")
player1 = authenticate()  # Calls the authenticate function to start the authentication process
print("Player 2, please log in to play the game:")
player2 = authenticate()  # Calls the authenticate function again for the second player

print("Welcome " + player1 + " and " + player2 + "!" + " You are now logged in and can play the game.")

import random

def create_deck():

    colours = ["red", "black", "yellow"]  #Gives each card a colour from red, black or yellow
    numbers = range(1,11)  #Gives each card a number from 1 to 10

    deck = []

    for colour in colours:
        for number in numbers:
            deck.append((colour, number))

    random.shuffle(deck)  #Shuffles the deck of cards

    return deck

my_deck = create_deck()

def round_winner(card1, card2):
    if card1[0] == card2[0]:  # Checks if the colours of both cards are the same
         if card1[1] > card2[1]:
             return 1  # Player 1 wins the round
         elif card1[1] < card2[1]:
             return 2  # Player 2 wins the round
         else:
             return 0  # It's a tie
    elif card1[0] == "red" and card2[0] == "black":
        return 1  # Player 1 wins the round
    elif card1[0] == "black" and card2[0] == "red":
        return 2  # Player 2 wins the round
    elif card1[0] == "yellow" and card2[0] == "red":
        return 1 # Player 1 wins the round
    elif card1[0] == "red" and card2[0] == "yellow":
        return 2 # Player 2 wins the round
    elif card1[0] == "black" and card2[0] == "yellow":
        return 1 # Player 1 wins the round
    elif card1[0] == "yellow" and card2[0] == "black":
        return 2 # Player 2 wins the round

player_cards = { # Dictionary to store the cards drawn by each player
    player1: [],
    player2: []
} 

while len(my_deck) >= 2:  # Continues the game until there are less than 2 cards left in the deck
        card1 = my_deck.pop()
        card2 = my_deck.pop()
        winner = round_winner(card1, card2)

        if winner == 1:
            player_cards[player1].append(card1)  # Adds player 1's card to their list of cards
            player_cards[player1].append(card2)  # Adds player 2's card to player 1's list of cards
        elif winner == 2:
            player_cards[player2].append(card1)  # Adds player 1's card to their list of cards
            player_cards[player2].append(card2)  # Adds player 2's card to player 2's list of cards
        elif winner == 0:
            print("It's a tie! No points awarded.")

        print(player1 + "'s card: " + str(card1))  # Displays player 1's card
        print(player2 + "'s card: " + str(card2))  # Displays player 2's card
        print(player1 + "'s score: " + str(len(player_cards[player1])))
        print(player2 + "'s score: " + str(len(player_cards[player2])))
        print("Winner of the round: Player " + str(winner))  # Displays the winner of the round
        input("Press Enter to continue to the next round...")  # Waits for user input before proceeding to the next round


if len(my_deck) < 2:
    print("Game over! No more cards left in the deck.")
    print("Final scores:")
    print(player1 + "'s score: " + str(len(player_cards[player1])))  # Displays player 1's final score
    print(player2 + "'s score: " + str(len(player_cards[player2])))  # Displays player 2's final score
    if len(player_cards[player1]) > len(player_cards[player2]):
        print(player1 + " wins the game!")  # Declares player 1 as the winner if they have more cards
        print(player1 + "'s cards: " + str(player_cards[player1]))
    elif len(player_cards[player1]) < len(player_cards[player2]):
        print(player2 + " wins the game!")  # Declares player 2 as the winner if they have more cards
        print(player2 + "'s cards: " + str(player_cards[player2]))


if len(player_cards[player1]) > len(player_cards[player2]):
    with open("winners.txt", "a") as Winners_file:
        Winners_file.write(player1 + " won the game with a score of " + str(len(player_cards[player1])) + "\n")  # Writes player 1's win to the file
elif len(player_cards[player1]) < len(player_cards[player2]):
    with open("winners.txt", "a") as Winners_file:
        Winners_file.write(player2 + " won the game with a score of " + str(len(player_cards[player2])) + "\n")  # Writes player 2's win to the file

winners_list = []  # List to store the winners of previous games

import random

with open("winners.txt", "r") as Winners_file:
    lines = Winners_file.readlines()  # Reads all lines from the winners file
    print("\nWinners of previous games:")
    for line in lines:
       winners_scores = line.split()
       name = winners_scores[0]  # Extracts the winner's name from the line
       score = int(winners_scores[-1])  # Extracts the winner's score from the line
       winners_list.append((name, score))  # Appends the winner's name and score as a tuple to the winners list

def sort_list(winners_list):
    winners_list.sort(key=lambda x: x[1], reverse=True)  # Sorts the winners list in descending order based on scores
    
sort_list(winners_list)

for i in range(0, 5):
    print(winners_list[i])
