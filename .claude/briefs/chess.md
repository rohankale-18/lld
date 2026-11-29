# Interviewer brief: chess

_For the coach/interviewer only. Do not show this file to the candidate._

## Answers to clarifying questions (reveal only when asked)
- Two players, standard 8x8 board and rules
- Validate moves per piece; check, checkmate, stalemate
- Castling, en passant, promotion - ask; often 'mention, don't implement'
- Move history; undo nice-to-have
- Console, no timers to start

## Core flows to implement
- makeMove(from, to) with validation
- Piece-specific move generation
- Detect check / checkmate

## Expected entities
Game, Board, Cell/Position, Piece (abstract) -> King/Queen/Rook/Bishop/Knight/Pawn, Color (enum class), Move, Player, MoveValidator, GameStatus

## What a strong design does
- Piece polymorphism for movement rules (or MoveStrategy per piece type) - LSP must hold
- Shared sliding-move helper for rook/bishop/queen
- Move as an object (Command) to support history/undo
- Check detection: does any opponent piece attack the king after the move

## Follow-ups (pick 1-3, hardest last)
- Add undo/redo
- Add a chess clock
- Add a new fairy piece
- Save/load game (PGN-like)

## Common pitfalls to watch for
- Board::isValidMove with a switch on piece type
- Pieces knowing about players/game status
- Ignoring 'move must not leave own king in check'
