# Go Fish Card Game (Python + Tkinter)

A simple two-player Go Fish card game built using Python and Tkinter. The goal of the project was to recreate the classic card game with a functional graphical interface and working game logic.

## Features

* Standard 52-card deck with shuffling
* Two-player turn-based gameplay
* Card drawing and request system (Ask for a rank)
* Automatic pair detection and scoring
* Hidden opponent cards during turns
* Temporary card reveal option
* Win detection based on number of collected pairs
* Simple GUI built with Tkinter

## How It Works

Each player is dealt 7 cards at the start. On each turn, a player selects a rank and asks the opponent for matching cards. If the opponent has them, they are transferred; otherwise the player draws from the deck ("Go Fish"). The game automatically checks for pairs and updates the score in real time.

The game ends when a player runs out of cards, and the winner is determined by the number of pairs collected.

## Tech Stack

* Python
* Tkinter (GUI)
* Random module (shuffling logic)

## What I Learned

* Building event-driven GUI applications
* Structuring game logic in Python
* Handling user interaction in real time
* Working with lists and dictionaries for game state management
