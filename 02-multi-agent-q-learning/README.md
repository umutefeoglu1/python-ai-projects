# Multi-Agent Q-Learning

Five agents share a dictionary-based Q-table and use epsilon-greedy action selection. The state is the relative direction to the nearest object.

## Run

From this directory, with Python 3:

```bash
python example_agent_umut.py
```

## Known limitations

Requires the original course-provided `foraging` module, not included. The final transition is not updated, and five episodes do not establish learning effectiveness.

## Context

Original university AI coursework source, preserved without algorithm changes.
