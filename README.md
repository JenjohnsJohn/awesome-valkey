# Awesome Valkey

Predict sorted-set ranks after repeated updates.

## Decision

Use ZADD to update the same member twice. Compare ZRANK before and after the score changes. Inspect ZRANGE when two members tie and check binary ordering of their names. Scores and rank positions are distinct quantities.

## Reading path

1. [Update a member](https://valkey.io/commands/zadd/)
2. [Read the ordered set](https://valkey.io/commands/zrange/)
3. [Check zero-based rank](https://valkey.io/commands/zrank/)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def ordered(writes):
    scores = dict(writes)
    return sorted(scores, key=lambda member: (scores[member], member.encode()))

assert ordered([("b",2),("a",2)]) == ["a","b"]
assert ordered([("a",1),("b",2),("a",3)]) == ["b","a"]
assert ordered([]) == []
```

## Limitations

Ascending order, UTF-8 members and finite integer scores only. Conditional writes and floating-point edge cases are outside this model. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
