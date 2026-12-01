facts = {"A", "B"}

rules = [
    ({"A", "B"}, "C"),
    ({"C"}, "D"),
    ({"D"}, "E")
]

goal = input("Enter goal: ")

while goal not in facts:
    new_fact = False

    for condition, result in rules:
        if condition.issubset(facts) and result not in facts:
            facts.add(result)
            print("Derived:", result)
            new_fact = True

    if not new_fact:
        break

if goal in facts:
    print("Goal reached!")
else:
    print("Goal not reached")