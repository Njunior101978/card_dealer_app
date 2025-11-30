#Nikkshai Junior
#CIS261
#Lab: Course Project Phase 1
#Date: 11/30/2025

import random


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
    
    def __str__(self):
        return f"{self.rank} of {self.suit}"


class Deck:
    def __init__(self):
        self.deck = []
        self.create_deck()
    
    def create_deck(self):
        ranks = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']
        suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        
        for suit in suits:
            for rank in ranks:
                card = Card(rank, suit)
                self.deck.append(card)
    
    def shuffle(self):
        random.shuffle(self.deck)
    
    def deal(self, num_cards):
        dealt_cards = []
        for i in range(num_cards):
            if len(self.deck) > 0:
                card = self.deck.pop(0)
                dealt_cards.append(card)
        return dealt_cards
    
    def count(self):
        return len(self.deck)


def main():
    print("Card Dealer")
    print()
    
    deck = Deck()
    deck.shuffle()
    
    print("I have shuffled a deck of 52 cards.")
    print()
    
    while True:
        try:
            num_cards = int(input("How many cards would you like?: "))
            
            if num_cards <= 0:
                print("Please enter a positive number.")
                continue
            
            if num_cards > deck.count():
                print(f"Only {deck.count()} cards left in the deck.")
                continue
            
            cards = deck.deal(num_cards)
            
            print()
            print("Here are your cards:")
            for card in cards:
                print(card)
            
            print()
            print(f"There are {deck.count()} cards left in the deck.")
            print()
            print("Good luck!")
            
            if deck.count() == 0:
                print("No more cards in the deck!")
                break
            
            print("Press any key to continue . . .")
            input()
            print()
            
        except ValueError:
            print("Invalid input. Please enter a number.")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()

