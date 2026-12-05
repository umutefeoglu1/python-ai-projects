# Smart Adaptive Pavlov

A rule-based strategy for repeated cooperation/defection games. It tracks the last two opponent moves and uses a probabilistic response to isolated defection.

## Run

From this directory, with Python 3:

```bash
python -c "from smart_pavlov import create_strategy; s = create_strategy(); print(s.play())"
```

## Known limitations

This is a custom Pavlov-inspired strategy, not canonical payoff-based Pavlov or a trained model. A full tournament runner is not included.

## Context

Original university AI coursework source, preserved without algorithm changes.
