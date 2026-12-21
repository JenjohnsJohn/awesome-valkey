def ordered(writes):
    scores = dict(writes)
    return sorted(scores, key=lambda member: (scores[member], member.encode()))


if __name__ == "__main__":
    assert ordered([("b",2),("a",2)]) == ["a","b"]
    assert ordered([("a",1),("b",2),("a",3)]) == ["b","a"]
    assert ordered([]) == []
    print("All examples passed")
