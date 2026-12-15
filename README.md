# Maze Rush · Human vs. Algorithms

**Rosemary** · Project 32 · Maze Solver Race

**[Play Maze Rush online](https://qs2175-netizen.github.io/Maze-Rush/)** · Runs in your browser using JavaScript. For the Python implementation, follow the local setup below.

Can a 38-step route cost less than a 20-step shortcut? On the demo maze, five mud tiles make the shorter route more expensive. Race four search algorithms on the same board or try to beat one yourself.

![Demo track showing the 20-step BFS route through mud and the 38-step A* route around it](demo.svg)

The diagram uses the paths returned by the Python solver on **Demo track**. Orange cells are mud. Both routes start at the white circle and end at the white square.

[Run locally](#run-the-python-version) · [Compare results](#try-the-demo) · [Controls](#play-and-experiment) · [Tests](#code-and-verification)

## Run the Python version

Extract the project or clone the repository. Open a terminal in the folder containing [race.py](race.py) and [MazeRush.html](MazeRush.html). Python 3.9+ is recommended. The server uses only the Python standard library.

| Platform | Start the game | Run the tests |
| --- | --- | --- |
| macOS or Linux | `python3 race.py` | `python3 -m unittest -v` |
| Windows | `py race.py` | `py -m unittest -v` |

Keep the terminal open. If the browser does not open automatically, follow the local address printed in the terminal. Start a race and check for **Python engine** below the boards. Press Ctrl+C in the terminal to stop the server.

**Offline option** — Double-click MazeRush.html to play entirely in JavaScript. The page also switches to **Offline engine** if the Python request fails or times out. To test the Python implementation, launch the server and use its printed address.

## Try the demo

Choose **Algorithm race → Demo track → Start race**. Compare the highlighted routes when all four searches finish.

| Algorithm | How it chooses the next cell | Steps | Cost |
| --- | --- | ---: | ---: |
| BFS | Explores in layers to minimize steps | 20 | 45 |
| DFS | Follows a branch before backtracking | 38 | 38 |
| Dijkstra | Prioritizes the lowest cost so far | 38 | 38 |
| A* | Adds Manhattan distance to the cost so far | 38 | 38 |

BFS crosses 15 floor tiles and 5 mud tiles, so the route costs 15 + 5 × 6 = 45. DFS happens to find the cheaper detour here. It has no optimality guarantee. Dijkstra and A* minimize cost. Manhattan distance is a lower bound because each move changes one coordinate by one and costs at least one unit.

## Play and experiment

- **Human vs AI** — Pick an opponent and press Start race. Move from the green dot to the flag with WASD, arrow keys or on-screen arrows. Try 3 cells per second for a first duel.
- **Speed** — Each algorithm explores one cell per tick. The first to explore the flag wins. The clock measures playback time, independent of CPU performance. The AI marker can jump between search branches.
- **Terrain** — Floor costs 1, grass 3 and mud 6. Walls block movement. The starting cell is free. Terrain affects cost without slowing movement.
- **Edit maze** — Choose a brush and drag to paint. Apply maze checks that the flag is reachable. Reset keeps the map. New maze creates another layout.
- **Statistics** — Visited counts distinct cells. Steps and Cost describe the final AI route. For a human they include every move, even backtracking.

## Code and verification

[MazeRush.html](MazeRush.html) generates connected mazes with randomized backtracking, opens extra passages and handles drawing, controls and offline search. [race.py](race.py) receives a flat grid at `POST /solve` and returns each search order and reconstructed path. Both implementations use the same neighbor order and tie handling.

[test_race.py](test_race.py) checks the demo routes and an unreachable goal. To compare the two engines manually, repeat the demo in the standalone file and the local server. Compare the Steps and Cost columns above.

### A quick experiment

On Demo track, select **Edit maze**, choose **Floor** and paint over all five mud tiles. Apply the change and rerun the race. The shortcut now costs 20. BFS still takes 20 steps, and both weighted searches should now find a 20-cost route. Select **Demo track** again to restore the original terrain.

## AI assistance

ChatGPT assisted with project design, code generation, tests, documentation and interface revisions. [Development prompts](MazeRush_Prompts.docx) reconstruct the exchanges for readability. The document is a retrospective summary.
