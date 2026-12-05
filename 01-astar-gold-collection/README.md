# A* Gold Collection Robot

A grid-based robot uses A* with Manhattan distance and a priority queue to find paths around obstacles. It greedily selects a reachable gold target and returns home after each collection.

## Run

From this directory, with Python 3:

```bash
python Task2_GoldCollection_AStar.py
```

## Known limitations

The animation mutates the grid and can erase gold or the home marker; A* is called twice per candidate. An empty path conflates unreachable and already-at-goal. The final message can claim all gold was collected even when some is unreachable.

## Context

Original university AI coursework source, preserved without algorithm changes.
