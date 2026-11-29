# Interviewer brief: snake-and-ladder

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Board of 100 cells, configurable
- Snakes and ladders placed at configured positions
- 2+ players, one die (configurable to 2 dice)
- Exact roll needed to finish? Ask - default: must land exactly on 100
- Game ends when first player finishes (or rank all players - ask)

## Core flows to implement
- Set up board with snakes/ladders
- Play turns until someone wins
- Apply snake/ladder jumps

## Expected entities
Game, Board, Cell, Jump/BoardEntity (Snake, Ladder or a single Jump with start/end), Player, Dice interface, turn queue

## What a strong design does
- Snake and Ladder can be one Jump(start,end) entity - or a common interface; discuss which
- Dice behind an interface (fair, loaded, multiple dice)
- Turn order with a queue
- Validation: no cycles, no jump starting at 100

## Follow-ups (pick 1-3, hardest last)
- Add crocodiles (go back 5) or mines (skip turn)
- Multiple dice and 'three sixes forfeits turn'
- Continue until all players finish and output ranks

## Common pitfalls to watch for
- Separate Snake and Ladder classes with duplicated logic and a type switch
- Random dice hard-coded (untestable)
