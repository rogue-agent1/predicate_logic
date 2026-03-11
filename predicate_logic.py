#!/usr/bin/env python3
"""Predicate logic evaluator — zero deps."""
class Domain:
    def __init__(self, elements): self.elements=set(elements)
    def forall(self, pred): return all(pred(x) for x in self.elements)
    def exists(self, pred): return any(pred(x) for x in self.elements)

class Predicate:
    def __init__(self, name, fn): self.name=name; self.fn=fn
    def __call__(self, *args): return self.fn(*args)

def test():
    D=Domain([1,2,3,4,5])
    positive=Predicate("positive", lambda x: x>0)
    even=Predicate("even", lambda x: x%2==0)
    gt3=Predicate(">3", lambda x: x>3)
    assert D.forall(positive)  # all positive
    assert not D.forall(even)  # not all even
    assert D.exists(even)  # some even
    assert D.exists(gt3)  # 4,5 > 3
    # Nested: ∀x ∃y (x+y=6)
    D2=Domain(range(1,6))
    assert D2.forall(lambda x: D2.exists(lambda y: x+y==6))
    print("Predicate logic tests passed!")
if __name__=="__main__": test()
