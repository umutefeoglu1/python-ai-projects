# Python AI Coursework Portfolio

Four academic Python projects exploring classical AI, reinforcement learning, game theory and rule-based decision-making. These are coursework implementations, not production systems or LLM agents.

## Projects

- [A* Gold Collection Robot](01-astar-gold-collection/): A grid-based robot uses A* with Manhattan distance and a priority queue to find paths around obstacles. It greedily selects a reachable gold target and returns home after each collection.
- [Multi-Agent Q-Learning](02-multi-agent-q-learning/): Five agents share a dictionary-based Q-table and use epsilon-greedy action selection. The state is the relative direction to the nearest object.
- [Smart Adaptive Pavlov](03-smart-pavlov/): A rule-based strategy for repeated cooperation/defection games. It tracks the last two opponent moves and uses a probabilistic response to isolated defection.
- [Auction Strategy](04-auction-strategy/): A stateful rule-based bidding strategy for ascending and descending auctions. It checks budget and fixed valuation thresholds of 80% and 70%.

## Verification

All four source files passed Python syntax parsing. A* completed a seeded smoke run (seed 42, animation delay disabled) with five collections; Pavlov and auction strategies passed basic isolated checks. Q-learning passed isolated state/action checks using a stub import, but the original environment was unavailable. These checks are not a comprehensive test suite.

## Usage and provenance

See each project README for run instructions and limitations. Original source files and their author metadata are unchanged. Before publishing, verify course sharing permissions and attribution, including any starter code or AI assistance. No license is asserted for material whose ownership has not been verified.
