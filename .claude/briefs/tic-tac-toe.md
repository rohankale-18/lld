# Interviewer brief: tic-tac-toe

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Board is N x N (default 3), configurable
- 2 players to start; each has a symbol
- Win = full row, column or diagonal; draw when board full
- Console game, no UI/networking
- Players can be human or computer

## Core flows to implement
- Start a game with N and 2 players
- makeMove(player, row, col) with validation
- Detect win/draw after each move

## Expected entities
Game, Board, Cell/Piece, Player (abstract) -> HumanPlayer/BotPlayer, Symbol (enum class), WinningStrategy, GameStatus

## What a strong design does
- Player is an interface; move choice for bots is a Strategy
- Win check is O(1) per move using row/col/diagonal counters, or a pluggable WinningStrategy
- Board only knows cells; Game owns turn order and status (SRP)
- Moves validated in one place; invalid moves return an error, not crash

## Follow-ups (pick 1-3, hardest last)
- Support N players and an N x N board
- Add undo (Command pattern / move history)
- Add a bot with an easy/hard difficulty
- Make the win rule pluggable (e.g. K-in-a-row on N x N)

## Common pitfalls to watch for
- All logic in Game::play()
- Hard-coded 3x3 win checks
- Checking the whole board for a win after every move without noting the cost
