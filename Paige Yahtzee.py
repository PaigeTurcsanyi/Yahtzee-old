#Yahtzee
#Purpose : To create a 2 player text based Yahtzee game
#Author: Paige Turcsanyi
#Date: Jan 25, 2025

# Setup the initial environment 
import random
import time
from time import sleep

# Dictionary of dice
dice = { 1 : "⚀",
         2 : "⚁",
         3 : "⚂",
         4 : "⚃",
         5 : "⚄",
         6 : "⚅"
         }
# Dictionaries of category numbers for both players
player_a_score_sheet = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None, 
                        7: None, 8: None, 9: None, 10: None, 11: None, 12: None, 13: None}
player_b_score_sheet = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None, 
                        7: None, 8: None, 9: None, 10: None, 11: None, 12: None, 13: None}
    
# Memory to keep track of wins across multiple games
player_a_wins = 0
player_b_wins = 0

#Functions:

def sheet(player_score_sheet):
    '''Displays score sheet for a given player'''
    print("Player's Score Sheet")
    print('-------------------------------')
    print('Category          Score')
    categories = ['Ones ', 'Twos ', 'Threes ', 'Fours ', 'Fives ', 'Sixes ', 'Three of a kind ', 'Four of a kind ', 'Full House ', 'Small straight', 'Large Straight', 'Yahtzee', 'Chance']
    for i in range(1, 14):
        score = player_score_sheet.get(i)
        score_display = str(score) if score is not None else '-' #if the score is set as None, it displays a dash.
        print(f'{i}. {categories[i-1]:<20} {score_display}') #indents the scores by 20
    print('-----------------------------------')
    
    
# rolling the dice 
def rollDice():
    '''rolls all dice that are not held in the cup'''
    for index in range(5):
        if held[index] == False: # we can roll the die at that location
            cup[index] = random.randint(1,6) #rolls die
    displayDice()


def displayDice():
    '''prints the list of current dice, indicating which are held.'''
    for index in range(5):
        if held[index]:
            print(f'{index+1}>{dice.get(cup[index])} ', end="") #indicates a held die
        else:
            print(f'{index+1}:{dice.get(cup[index])} ', end="")
    print()

def holdDie(index):
    '''Holds the given die number'''
    if 1 <= index <= 5:
        if cup[index-1] == 0:
            held[index-1] = False
            print(f'Die {index} not found')
            return False
        else:
            held[index - 1] = True #adds the die # to the held list
            print(f'Die {index} successfully held')
            return True
    return False 

def releaseDie(index):
    '''Releases the given die number'''
    if 1 <= index <= 5:
        held[index - 1] = False #removes die # from the held list
        print(f'Die {index} successfully released')
        return True
    return False  # let the calling method know if successfully released

def validate_score(category, dice_faces):
    '''Checks if the cup holds the requirements for each category. Returns either the category score or a 0 accordingly'''
    if category >= 1 and category <= 6:  # Scoring for ones,twos,threes,fours,fives,and,sixes
          return sum(die for die in dice_faces if die == category) #Returns the sum of the die with the face # of category given
        
    elif category == 7: # Three of a kind
        return sum(dice_faces) if any(dice_faces.count(die) >= 3 for die in dice_faces) else 0 #returns the sum of the cup faces if there is a three of a kind

    elif category == 8: # Four of a kind
        return sum(dice_faces) if any(dice_faces.count(die) >= 4 for die in dice_faces) else 0 #returns the sum of the cup faces if there is a four of a kind


    elif category == 9:  # Full house
        counts = [dice_faces.count(die) for die in set(dice_faces)]  # Get counts of each unique die
        if sorted(counts) == [2, 3]:  # Check if we have two of one die and three of another
            return 25
        return 0
    
    elif category == 10: # Small Straight
        sequences = [[1, 2, 3, 4], [2, 3, 4, 5], [3, 4, 5, 6]]
        for seq in sequences: #checks each sequence, first that matches is returned as true
            if all(num in dice_faces for num in seq): # If all integers in a valid sequence are present in the dice faces list, return score
                return 30
        return 0

    elif category == 11: # Large Straight
        return 40 if sorted(dice_faces) in [[1, 2, 3, 4, 5], [2, 3, 4, 5, 6]] else 0
        
    elif category == 12:  # Yahtzee
        if 0 not in cup and len(set(dice_faces)) == 1:  # Check that no dice are None and all are identical
            return 50
        return 0

    elif category == 13: # Chance score
        return sum(dice_faces) #Returns full sum of dice faces
    else:
        return 0 #return 0 if an error occurs


def help_Commands():
    '''Prints the full command list for the user'''
    print('''Commands:
            sheet - display's player's score sheet
            score - call to score your cup, then choose a category to score
            (roll)Dice - roll all non held die
            (display)Dice - shows all of a player's dice
            (hold)Die - call to hold a die, then select which die
            (release)Die - call to release a die, then select a die
            (show)Categories - returns list of all categories to score in
            ''')
    
def show_categories():
    '''Prints list of categories, and their requirements'''
    print('''\
Score Categories are:
1. Ones - sum of all ones
2. Twos - sum of all twos
3.Threes - sum of all threes
4. Fours - sum of all fours
5. Fives - sum of all fives
6. Sixes - sum of all sixes
7. Three of a Kind - sum of all dice if there any three die are identical
8. Four of a kind - sum of all dice if there any four die are identical
9. Full House - 25 points for two of a kind and three of a kind
10. Small Straight - 30 points for a sequence of 4 
11. Large Straight - 40 points for a sequence of 5
12. Yahtzee - 50 points if all 5 dice are identical 
13. Chance - sum of all dice
''')
    
def score_turn(player_score_sheet):
    '''Checks if the category is availible to score in, ensuring user is aware before they score a 0'''
    while True:  # Use a loop to allow re-prompting for valid input
        category = input("Which category would you like to score? (or type (e)xit to cancel)").strip().lower()
        
        if category == 'exit' or category == 'e':
            print("Scoring canceled.")
            return False  # Indicate scoring was not completed
        
        # Check if the input is a number
        if category.isnumeric():
            category = int(category)  # Convert input to an integer
            
            # Check if the category is valid and unscored
            if category in player_score_sheet and player_score_sheet[category] is None:
                dice_faces = cup[:]  # Get the current dice values
                score = validate_score(category, dice_faces)
                
                # If score is 0, confirm with the player
                if score == 0:
                    confirmation = input("This category will score 0 points. Are you sure you want to score here? (yes/no): ").strip().lower()
                    if confirmation != 'yes':
                        print("Scoring canceled. Please choose another category.")
                        continue  # Go back to the start of the loop to choose again
                
                # Assign the score and exit the loop
                player_score_sheet[category] = score
                print(f"Scored {score} in category {category}")
                return True # Exits loop
            
            else:
                print("Invalid or already scored category. Please choose another.")
        else:
            print("Invalid input. Please enter a number between 1 and 13.")

def playerTurn(player_name, player_score_sheet):
    '''The main player turn loop, allowing for a maximum of three rolls and stopping once a category is scored.'''
    global held, cup #ensures global variables can be modified
    cup = [0, 0, 0, 0, 0] #Ensures that cup and held are cleared before the turn
    held = [False, False, False, False, False]
    print(f"{player_name}'s turn") 
    rolls_left = 3 #sets the rolls left for the turn to 3
    while rolls_left > 0:
        command = input("What would you like to do? ").replace(' ' , '').lower()    
        if command == 'sheet':
           sheet(player_score_sheet) #calls for score sheet for that player
           
        elif command == 'score':
            # Call the score_turn function and check if scoring was completed
            score_completed = score_turn(player_score_sheet)
            if score_completed:  # If scoring is completed, end the turn
                print(f"{player_name}'s turn is over.")  # Announce the end of the turn
                return  # Exit the function to end the turn
                
        elif command == 'rolldice' or command == 'roll':
            rolls_left -= 1 #When dice are rolled, rolls left decreases by one
            rollDice()
         
        elif command == 'holddie' or command == 'hold':
            index = input('Which die do you want to hold? (1-5): ').strip()
            if index.isnumeric():  # Check if the input is numeric
                index = int(index)  # Convert to an integer
                if 1 <= index <= 5:  # Check if the number is within range
                    holdDie(index)
                else:
                    print("Invalid die number. Please enter a number between 1 and 5.")
            else:
                print("Invalid input. Please enter a number between 1 and 5.")

        elif command == 'releasedie' or command == 'release':
            index = input('Which die do you want to release? (1-5): ').strip()
            if index.isnumeric():  # Check if the input is numeric
                index = int(index)  # Convert to an integer
                if 1 <= index <= 5:  # Check if the number is within range
                    releaseDie(index)
                else:
                    print("Invalid die number. Please enter a number between 1 and 5.")
            else:
                print("Invalid input. Please enter a number between 1 and 5.")
                  
        elif command == 'displaydice' or command == 'display':
            displayDice()
            
        elif command == 'h' or command == 'help':
            help_Commands()
            
        elif command == 'categories':
            show_categories()

        else:
            print('Error - Invalid command. Type (h)elp for a list of commands')
            
    if rolls_left == 0: #once all rolls are exhausted, score must be placed.
        print("0 rolls left. You must now select a category to score.")
        while not score_turn(player_score_sheet):  # Loop until scoring is completed
            print("You must score to end your turn.")
        print(f"{player_name}'s turn is over.")  # Announce the end of the turn

#Main game loop
while True:
    print("""\
 __   __    _   _              
 \ \ / /_ _| |_| |_ ______ ___ 
  \ V / _` | ' \  _|_ / -_) -_)
   |_|\__,_|_||_\__/__\___\___|
                               """) ; sleep(1.0)
    print('Welcome to Yahtzee! For help type (h)elp'); sleep(2.0)
    show_categories() ; sleep(1.0)

    while True:
        #Two player turns, looped:
        playerTurn("Player A", player_a_score_sheet)
        playerTurn("Player B", player_b_score_sheet)

        # Check if both players have filled all their score categories
        if all(value is not None for value in player_a_score_sheet.values()) and all(value is not None for value in player_b_score_sheet.values()):
            print("Game over!") ; sleep(0.5)
            
            # Calculate the final scores for each player
            player_a_total = sum(score for score in player_a_score_sheet.values() if score is not None)
            player_b_total = sum(score for score in player_b_score_sheet.values() if score is not None)

            # Display the final score sheets and scores
            print("Player A's Final Score Sheet:") ; sleep(0.5)
            sheet(player_a_score_sheet) ; sleep(0.5)
            print(f"Player A's final score: {player_a_total}") ; sleep(0.5)

            print("Player B's Final Score Sheet:") ; sleep(0.5)
            sheet(player_b_score_sheet) ; sleep(0.5)
            print(f"Player B's final score: {player_b_total}") ; sleep(0.5)

            # Determine the winner
            if player_a_total > player_b_total:
                print("Player A wins!") ; sleep(0.5)
                player_a_wins += 1
            elif player_b_total > player_a_total:
                print("Player B wins!") ; sleep(0.5)
                player_b_wins += 1
            else:
                print("It's a tie!") ; sleep(0.5)
                player_a_wins += 1
                player_b_wins += 1
            
            print(f'Player A wins: {player_a_wins} Player B wins: {player_b_wins}') ; sleep(0.5)

            # Ask to play again
            play_again = input('Do you want to play again? (yes/no): ').strip().lower()
            if play_again == 'no':
                quit()
            elif play_again == 'yes':
                # Reset the game state for a new game
                player_a_score_sheet = {i: None for i in range(1, 14)}
                player_b_score_sheet = {i: None for i in range(1, 14)}
                break  #starts new game by exiting nested loop