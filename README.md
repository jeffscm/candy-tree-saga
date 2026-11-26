# Candy Tree Saga

A mobile match-three game where clearing puzzle levels advances an illustrated storybook campaign. I led game design and technical direction, connecting board difficulty, player progression and story pacing.

![Candy Tree Saga puzzle board and illustrated story screen from a development build](development-build.jpg)

## Inside the game

The mobile game uses Unity, C# and UI Toolkit. A level has two jobs. Its move budget creates tension on the board, and completing it gives the player a reason to turn the page. The two development-build captures above show both sides of that loop.

## Try a board decision

Run `python3 demo.py` to see a small board and every adjacent swap that creates a line of at least three. The standalone example uses letters so you can verify each result by eye. Coordinates start at row 1, column 1. Edit BOARD to explore how a single tile changes the available moves.

For the next design question, how many moves should a level allow, see the [move-budget simulator and agentic coding demo](https://github.com/jeffscm/match3-move-budget).

**Design and technical direction** · Jefferson Scomacao
