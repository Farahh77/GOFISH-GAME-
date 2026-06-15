import tkinter as tk
from tkinter import ttk, messagebox
import random
import time




# In this section, I made lists of the card types that exist in any standard deck. I made a list for the ranks(all numbers)
# and a list for the suits (all shapes like hearts, diamonds, spades)
Ranks= ["2","3","4","5","6","7","8","9","10","J","Q","K","A"]
Suits= ["♡", "♢", "♣", "♠"]
Hidden_Cards= ["🂠"] #This emoji is used to hide the opponent's cards.

#Here, I will create a function for managing the card decks and how they will look like
def card_deck():
    decks =[]
    for rank in Ranks:
        for suit in Suits:
            decks.append(rank + suit)
            #I have created a for loop to iterate through each suit and rank, adding them together to display both in the deck for each player's card. As requested in the manual, each player's cards are shown as buttons with emojis (such as 7♣, A♠, etc.).
    return decks

# Player data function
#This function sets up each player with a name, a hand (their cards), and their score (how many pairs they collected).
def player_data(name):
    return {
        "name": name,
        "hand": [],
        "pairs": 0
    }
#This function will allow the player draw a card from the top of the deck.
#I used deck[0] to get the first card using index
#del deck[0] removes the card drawn by player so it's no longer in the deck adn then it returns it.
#If the deck is empty (len(deck) = = 0), it returns None, meaning there's no card to draw.
def draw_card(deck):
    if len(deck)> 0:
        card = deck[0] #Take the first card
        del deck[0] #Remove it from the deck
        return card
    return None




#This function will check if a player has any pairs of cards (two cards of the same rank).expected to be a dictionary containing the player's data (hand of cards and pair count).
#I will use a dictionary to count the occurrences of each rank in the player's hand.
#If a rank appears twice or more, it counts how many pairs can be formed (divisible by 2)
#I will also update the player’s hand by removing the paired cards and increment heir pair count.

def check_pairs(player):
    ranks = {}
    for card in player["hand"]:
        rank = card[:-1] #this will remove the suit in the card which is defined by the deck above
        #Extracts the rank of the card by taking all characters except the last one ( the suit). For example, if the card is "5♣", rank will be "5".
        if rank in ranks:
            ranks[rank] += 1
        else:
            ranks[rank] = 1
    for rank, count in ranks.items():#It will iterate through the items in the ranks dictionary, where rank is the card rank and count is the number of occurrences of that rank in the player's hand.
        if count >=2: # Checks if the count of the current rank is two or more. This will give us an indication that there are pairs to process.
            pairs = count // 2 #Calculates how many pairs can be formed from the count of cards of that rank (for example 7). For instance, if there are 4 cards of rank "7", pairs will be 2.
            player["pairs"] += pairs #added to pairs count to show the score

            removed_cards=0
            new_hand=[]
            for card in player["hand"]:
                card_rank = card[:-1]
                if card_rank == rank and removed_cards < pairs * 2:
                    removed_cards += 1
                else:
                    new_hand.append(card)
            player["hand"] = new_hand

# the previous part of the code starting from "removed_card" aims to keep track of how many cards have been removed from the player's hand due to pairing.
#removed_cards is a counter
#new_hand is a new list that will store the cards that remain in the player's hand after the pairs are removed.
# after this I will start another loop to iterate through each card in the player's hand again to filter out the paired cards.
#Then, I did a check statement to see if the current card's rank (maybe 6) matches the rank being processed AND whether the number of removed cards is less than twice the number of pairs (since each pair consists of 2 cards).
#If the card is not one of the paired cards, it appends the card to the new_hand list and then iI will make the new hand empty of excluded pairs to play another round.

#Let’s say I have the following cards in my hand:"7♣", "7♦", "7♥", "9♠".
#Suppose the function has identified that there are pairs of "7"!
#for the first "7♣":card_rank becomes "7", the first condition (card_rank == "7") is True. If removed cards are 0 and pairs are 2, then removed < 4 is True.
#So, it increments removed_cards.
#For the second "7♦": card_rank becomes "7" again.The conditions are still True, so it increments removed again.
#but when it checks the "9♠":card_rank becomes "9". The first condition is False ("9" != "7"), so it skips this card and adds it to new_hand.
#This process continues until all cards are checked, and the appropriate pairs are removed from the player's hand.


class GoFishGame:
    def __init__(self, root):
        self.root = root
        self.root.title("GoFish Game- First to Empty Hands Wins")
        self.root.geometry("300x250")

        self.deck = card_deck() # I created the card deck using the card_deck function defined earlier.
        random.shuffle(self.deck) # I shuffle the deck to randomize the card order.

        self.player1 = player_data("Player 1")
        self.player2 = player_data("Player 2")
        self.current_player = self.player1
        self.opponent = self.player2

        for i in range(7): #I did it in the range of 7 cards because this is a requirement for each player
            #THE i here will iterate over random decks and draw 7 cards for each player from draw card function
            self.player1["hand"].append(draw_card(self.deck))
            self.player2["hand"].append(draw_card(self.deck))

        check_pairs(self.player1)
        check_pairs(self.player2)

        self.GUI_Layout()  #I call the method to set up the graphical user interface.
        self.update_GUI()  # I update the GUI to show the initial state of the game.


    def GUI_Layout(self):
            self.top_frame=tk.Frame(self.root)
            self.top_frame.pack(pady=2)
            #I want to create a frame called top_frame to hold elements related to Player 1, like their hand and pairs. Using a frame will help me  group related widgets together.


            self.middle_frame = tk.Frame(self.root)
            self.middle_frame.pack(pady=2)
            #I’m creating another frame called middle_frame for Player 2’s elements, just like I did for Player 1 to keep things organized.

            self.bottom_frame = tk.Frame(self.root)
            self.bottom_frame.pack(pady=2)
            # I’m creating a bottom_frame to hold the status label and buttons of each player's turn. This separates the game controls from the player data or cards

            self.labelP1 = tk.Label(self.top_frame, text="Player 1's Hand:", font=("Arial", 12,"bold"), fg="blue")
            self.labelP1.pack() #I create a label for player 1 and add it to the top frame that will display everything that belongs to that player

            self.cardsP1_frame = tk.Frame(self.top_frame)
            self.cardsP1_frame.pack(pady=2)
            #I’m creating a frame called cards1_frame to hold the actual cards for Player 1.

            self.pairsP1_label = tk.Label(self.top_frame, text="Player 1's Pairs: 0", font=("Arial", 10))
            self.pairsP1_label.pack() # A label for pair scoring for player 1
            self.labelP2 = tk.Label(self.middle_frame, text="Player 2's Hand:", font=("Arial", 12,"bold"), fg="red")
            self.labelP2.pack()

            self.cardsP2_frame = tk.Frame(self.middle_frame)
            self.cardsP2_frame.pack(pady=2)

            self.pairsP2_label = tk.Label(self.middle_frame, text="Player 2's Pairs: 0", font=("Arial", 10))
            self.pairsP2_label.pack()

            self.status_label = tk.Label(self.bottom_frame, text="", font=("Arial", 10))
            self.status_label.pack()
            #I’m creating a status label to display messages about the game state (like whose turn it is).
            # I will start with empty text and use Arial font size 10.

            # Creating a frame for the "Ask for" section
            self.ask_frame = tk.Frame(self.bottom_frame)
            self.ask_frame.pack()

            # Add "Ask for:" label
            tk.Label(self.ask_frame, text="Ask for:").pack(side=tk.LEFT)

            self.rank_var = tk.StringVar()
            self.rank_menu = tk.OptionMenu(self.ask_frame, self.rank_var, "")
            self.rank_menu.pack(side=tk.LEFT, padx=5)

            self.ask_button = tk.Button(self.ask_frame, text="Ask", command=self.ask_for_card)
            self.ask_button.pack(side=tk.LEFT)
            # I’m creating a button labeled "Ask" in the bottom_frame. When clicked, it will trigger the ask_for_card method,

            # I’m creating a StringVar called rank_var to hold the selected rank from a dropdown menu. This will allow me to track what card rank the player wants to ask for.
            #I’m creating a dropdown menu (OptionMenu) in the bottom_frame, which lets the player select a card rank to ask for.
            #When the GUI is built, the player sees the dropdown menu with ranks like "A", "2", "3", ..., "K". They can click on it to select a rank.
#When the player selects a rank (e.g., "5"), rank_var automatically updates to hold the value "5".
#Later, when the player clicks the "Ask" button, the game can access rank_var.get() to find out which rank the player selected. For example, if they selected "5", it will for sure then select this value:

            self.show_button = tk.Button(self.bottom_frame, text="Show Opponent's Cards",
                                         command=self.show_opponent_cards_func)
            self.show_button.pack(side=tk.BOTTOM, pady=5)
            self.show_opponent_cards = False #This initializes a variable that tracks whether the opponent's cards should be shown. It starts as False, meaning the cards are hidden.





    def update_GUI(self): #This line defines the update_GUI method. It is part of the GoFishGame class and is responsible for updating the graphical user interface (GUI) whenever it is called.
        # Destroy old card frames
        self.cardsP1_frame.destroy()
        self.cardsP2_frame.destroy()
        #These lines remove the previous frames that displayed Player 1's and Player 2's cards.
        #This is necessary because we need to refresh the display to show the current state of the game.
        #When the game starts, both players are dealt 7 cards (the standard number of cards as mentioned in manual). I display these cards in their respective frames.
        # Player 1 draws a card from the deck and now has 8 cards.
        # Player 2 has also drawn a card and their count increases from 7 to 8.
        #If I did not destroy and recreate the frames:
        # Player 1’s frame might still show 7 cards, and the new card would be incorrectly added without removing the old ones.
        # This would confuse players, as they wouldn’t know which cards are actually in their hands.


        # Creating new frames in the right place
        self.cardsP1_frame = tk.Frame(self.top_frame)  # For Player 1
        self.cardsP1_frame.pack(pady=2)

        self.cardsP2_frame = tk.Frame(self.middle_frame)  # For Player 2
        self.cardsP2_frame.pack(pady=2)

        # Show Player 1's cards
        if self.current_player == self.player1 or self.show_opponent_cards:
            for card in self.player1["hand"]: #This starts a loop that goes through each card in Player 1's hand.
                button = tk.Button(self.cardsP1_frame, text=card, command=self.create_set_rank_function(card[:-1]))
                #ere, a button is created for each card. The button's text shows the card itself. The command attribute is set to a function that allows us to set the rank when the button is clicked.
                # The rank is obtained by removing the suit part of the card (card[:-1]).
                button.pack(side=tk.LEFT)
        else:
            for _ in self.player1["hand"]:
                #The underscore (_) is a common convention in Python to indicate that the loop variable is not going to be used.
                #This means that while we are looping through the cards, we don't actually need the value of each card—just the count to determine how many labels to create for the button cards.
                #The text attribute of the label is set to Hidden_Cards[0], which presumably contains a symbol or text representing a hidden card (like "🂠" or "Hidden").
#This is done instead of showing the actual card values because the game logic dictates that the cards should remain hidden from Player 1 when it's not their turn.
                label = tk.Label(self.cardsP1_frame, text=Hidden_Cards[0])
                label.pack(side=tk.LEFT)

        # Show Player 2's cards #SAME PROCESS FOR PLAYER 2
        if self.current_player == self.player2 or self.show_opponent_cards:
            for card in self.player2["hand"]:
                button = tk.Button(self.cardsP2_frame, text=card, command=self.create_set_rank_function(card[:-1]))
                button.pack(side=tk.LEFT)
        else:
            for _ in self.player2["hand"]:
                label = tk.Label(self.cardsP2_frame, text=Hidden_Cards[0])
                label.pack(side=tk.LEFT)



        # Update status
        self.status_label.config(text=self.current_player["name"] + "'s turn - Select a Rank to ask for")
        #This updates the status label to indicate whose turn it is, displaying the current player's name and prompting them to select a rank.

        # Update pairs display
        self.pairsP1_label.config(text=f"Player 1's Pairs: {self.player1['pairs']}")
        self.pairsP2_label.config(text=f"Player 2's Pairs: {self.player2['pairs']}")
        #These lines update the labels showing how many pairs each player has collected, using formatted (f) strings to display the counts.

        # Dropdown update
        ranks_temp = [card[:-1] for card in self.current_player["hand"]]
        self.rank_var.set(ranks_temp[0] if ranks_temp else "") #This line checks if ranks_temp has any ranks.
#If it does (if ranks_temp), it sets self.rank_var to the first rank in that list (ranks_temp[0]).
#If ranks_temp is empty (meaning the player has no cards), it sets self.rank_var to an empty string ("").


        #Here, self.current_player["hand"] refers to the cards currently held by the player whose turn it is.
#The card[:-1] part takes each card and slices it to remove the last character.
#Example: If a card is "5♠" (5 of Spades), card[:-1] gives you "5".
#So, ranks_temp becomes a list of just the ranks of the cards in the current player’s hand, without the suit

        # Update the OptionMenu
        self.rank_menu["menu"].delete(0, "end")  # Clear existing menu
        for rank in ranks_temp:
            self.rank_menu["menu"].add_command(label=rank, command=lambda value=rank: self.rank_var.set(value))
            #This loop goes through each rank in ranks_temp.
#For each rank, it adds a new command to the dropdown menu.
#label=rank sets the text that will be displayed in the dropdown.
#command=lambda value=rank: self.rank_var.set(value) creates a command that sets self.rank_var to the selected rank when that option is clicked.
#The use of lambda here allows me to capture the current rank for each button.

        if len(self.player1["hand"]) == 0 or len(self.player2["hand"]) == 0:
            self.end_game()

    def create_set_rank_function(self, rank):
        # Create a function to set the rank
        def set_rank():
            self.rank_var.set(rank)

        return set_rank

    def show_opponent_cards_func(self): #Here this is a function that tells if the function is called from clicking the button of show the opponents cards, then the cards will flip and be shown for
        #3000 miliseconds and then it will hide again and the hide_opponent cards function will be called instead
        self.show_opponent_cards = True
        self.update_GUI()
        self.root.after(3000, self.hide_opponent_cards)


    def hide_opponent_cards(self):
        self.show_opponent_cards = False #The cards will always be hidden as long as the condition is false and the button is not clicked
        self.update_GUI()




    def ask_for_card(self):  # Here I this function is responsible for handling the player's request to ask the opponent for a card of a specific rank.
        rank = self.rank_var.get()  # I used .get to extract the value of the rank from the rank menu
        if not rank: #If the rank is empty (meaning the player hasn’t selected anything), the function simply returns. This prevents further processing since a valid rank is required from the player
            return

        check_pairs(self.current_player)
        self.update_GUI()  # Update the display

        # Check if the current player has the requested rank
        if rank not in [card[:-1] for card in self.current_player["hand"]]: #This checks if the current player actually has a card of the requested rank.

#printing a message for player to undestand what is happening
            messagebox.showinfo("Invalid", "You must have the card rank you want to ask for!")
            return

        # Collect matching cards from the opponent
        opponent_cards = [card for card in self.opponent["hand"] if card[:-1] == rank] #This line creates a list of cards from the opponent's hand that match the requested rank.

        if opponent_cards:
            for card in opponent_cards:
                self.current_player["hand"].append(card)
            self.opponent["hand"] = [c for c in self.opponent["hand"] if c[:-1] != rank]
            check_pairs(self.current_player)
            messagebox.showinfo("Success", f"{self.opponent['name']} gave you {len(opponent_cards)} card(s)!")

            #If the opponent has cards of the requested rank, each card is added to the current player's hand.
#The opponent's hand is updated to remove those cards. check_pairs is called again to check for any new pairs formed.
#A success message is displayed to indicate how many cards were received.
        else:
            messagebox.showinfo("Go Fish", f"{self.opponent['name']} says Go Fish!")
            #If the opponent does not have any matching cards, a message box informs the player that the opponent says "Go Fish."
            drawn = draw_card(self.deck) #The player attempts to draw a card from the deck.


            if drawn:
                self.current_player["hand"].append(drawn)
                if drawn[:-1] == rank:
                    messagebox.showinfo("Lucky!", f"You drew the same rank: {drawn}. Go again!")
                    check_pairs(self.current_player)  # Update pairs again
                    self.update_GUI()
                    return
#If the drawn card matches the requested rank, a message is displayed, and the player gets another turn. The pairs are checked again, and the GUI is updated.
 # Here, I did this logic because what if both players dont have any matched ranks, then the solution would be that they will draw a card from the deck avalable

        # Switch players
        self.current_player, self.opponent = self.opponent, self.current_player
        self.update_GUI()
        #The players switch roles. The current player becomes the opponent, and vice versa. The GUI is updated to reflect this change.


        if len(self.player1["hand"]) == 0 or len(self.player2["hand"]) == 0:
            self.end_game()



    def end_game(self):
        # Determine the winner based on pairs collected
        if self.player1["pairs"] > self.player2["pairs"]:
            winner = "Player 1 wins!"
        elif self.player2["pairs"] > self.player1["pairs"]:
            winner = "Player 2 wins!"
        else:
            winner = "It's a tie!"

        # Show the game over message
        messagebox.showinfo("Game Over",
                            f"Game finished!\n{winner}\n"
                            f"Player 1 pairs: {self.player1['pairs']}\n"
                            f"Player 2 pairs: {self.player2['pairs']}")

        # Disable game controls
        self.ask_button.config(state=tk.DISABLED)
        self.show_button.config(state=tk.DISABLED)







#running/calling the game of GO FISH
if __name__ == "__main__":
    root = tk.Tk()
    game = GoFishGame(root)
    root.mainloop()

#References:
# The link I learnt destroy method from:https://www.geeksforgeeks.org/destroy-method-in-tkinter-python/
# The link I learnt time method from, I mean to flip the cards for a couple amount of time so that it doesn't stay forever:
#https://www.geeksforgeeks.org/python-time-module/
# The link I learnt option menu from in details:https://www.pythontutorial.net/tkinter/tkinter-optionmenu/
# The link I learnt config method:
#https://coderslegacy.com/python/tkinter-config/
#https://stackoverflow.com/questions/42511123/utility-of-config-in-python-tkinter
# The link I learnt after method:https://www.geeksforgeeks.org/python-after-method-in-tkinter/
# Th link I learnt Lambda from:https://coderslegacy.com/python/tkinter-lambda/
