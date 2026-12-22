# Compare the targeting agents

Run these four-turn examples from the project root. Each uses the same seed
and shows the ship after each turn. The first salvo lands before the ship moves.
The last turn ends at the limit, so the ship stays in place.

The numbers below come from [Experiment 1](../results/exp1_main.csv).
Each Mode A pairing used 100 games on a 10 by 10 board with three shells per
turn and a 60-turn limit. The first number is mean shells used, including
180 shells for a timeout. The second is the percentage of games won.
The short demonstrations illustrate decisions and use a different turn limit.

## SEARCH - Compare A* and breadth-first sweeps

```bash
python -m battleship.play --agent SEARCH --enemy E1 --seed 3 --max-turns 4 --show-ship
```

Repeat with `--agent-method bfs`. Compare the order of cells before and after the first contact. A* uses Manhattan distance to prioritize cells near its goal.

E0 **122.07 shells, 72% won** | E1 **157.44 shells, 43% won** | E2 **164.25 shells, 29% won**


## GAME - Explore adversarial move selection

```bash
python -m battleship.play --agent GAME --enemy E1 --seed 3 --max-turns 4 --show-ship
```

Try `--agent-method minimax` and then `--agent-method alphabeta`. Both evaluate the worst legal reply. Pruning can skip branches whose scores cannot change the decision.

E0 **35.70 shells, 100% won** | E1 **24.30 shells, 100% won** | E2 **23.49 shells, 100% won**


## LP - Inspect mixed strategies

```bash
python -m battleship.play --agent LP --enemy E1 --seed 3 --max-turns 4 --show-ship
```

The rows of the payoff matrix represent shots. Each column represents a likely placement. Change the seed to see another sample from the mixed strategy.

E0 **43.59 shells, 99% won** | E1 **29.28 shells, 100% won** | E2 **26.28 shells, 100% won**


## BAYES - Trace observations without prediction

```bash
python -m battleship.play --agent BAYES --enemy E1 --seed 3 --max-turns 4 --show-ship
```

Add `--reveal-p 1` and compare the revealed cells with the next salvo. The posterior describes the ship at the moment of impact.

E0 **110.73 shells, 82% won** | E1 **119.82 shells, 77% won** | E2 **102.90 shells, 87% won**


## HMM - Trace the prediction step

```bash
python -m battleship.play --agent HMM --enemy E1 --seed 3 --max-turns 4 --show-ship
```

Repeat the BAYES reveal exercise here. HMM propagates the posterior through possible moves. Try `--assumed-enemy E0` to see how a different movement assumption affects targeting.

E0 **34.83 shells, 100% won** | E1 **25.44 shells, 100% won** | E2 **25.41 shells, 100% won**


## QL - Compare learned targeting tactics

```bash
python -m battleship.play --agent QL --enemy E1 --seed 3 --max-turns 4 --show-ship
```

The policy chooses among probability ranking, contact pursuit, a checkerboard sweep and exploration. Compare the cells before and after a hit. The stored values are in [the Q table](../results/q_table.json).

E0 **120.06 shells, 79% won** | E1 **122.19 shells, 67% won** | E2 **110.91 shells, 86% won**


## CSP - Reconstruct feasible placements

```bash
python -m battleship.play --agent CSP --enemy E1 --seed 3 --max-turns 4 --show-ship
```

Pick a hit and list its orthogonal neighbours. Remove neighbours marked as misses in that salvo. The remaining pairs are candidates for the ship before its move.

E0 **113.10 shells, 83% won** | E1 **125.43 shells, 73% won** | E2 **111.54 shells, 74% won**


## LOGIC - Reason from hit and miss clauses

```bash
python -m battleship.play --agent LOGIC --enemy E1 --seed 3 --max-turns 4 --show-ship
```

For each miss, rule out every adjacent pair containing that cell. If all surviving pairs share a cell, occupancy of that cell follows from the observations. Try a forced reveal with `--reveal-p 1`.

E0 **106.62 shells, 81% won** | E1 **116.82 shells, 76% won** | E2 **116.31 shells, 72% won**


## GA - Interpret evolved scoring weights

```bash
python -m battleship.play --agent GA --enemy E1 --seed 3 --max-turns 4 --show-ship
```

Check the [stored genome](../results/ga_genome.json). Its features combine placement frequency, contact proximity and checkerboard parity. Compare the first shots with shots after a reveal.

E0 **91.83 shells, 88% won** | E1 **105.60 shells, 61% won** | E2 **109.29 shells, 60% won**
