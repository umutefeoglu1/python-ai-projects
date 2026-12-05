# Auction Strategy

A stateful rule-based bidding strategy for ascending and descending auctions. It checks budget and fixed valuation thresholds of 80% and 70%.

## Run

From this directory, with Python 3:

```bash
python -c "from my_strategy import strategy_ascending; s = strategy_ascending(3); s.set_money(100); s.set_value(100); print(s.interested(75, 3))"
```

## Known limitations

Requires initialization of value and budget before decisions. The competitor count and auction count do not affect decisions. A full auction runner is not included.

## Context

Original university AI coursework source, preserved without algorithm changes.
