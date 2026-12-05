def resolve(c1, c2):
    results = []

    for literal in c1:
        if literal.startswith("~"):
            opposite = literal[1:]
        else:
            opposite = "~" + literal

        if opposite in c2:
            new_clause = (c1 - {literal}) | (c2 - {opposite})
            results.append(new_clause)

    return results


def resolution(clauses):
    while True:
        new = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                resolvents = resolve(clauses[i], clauses[j])

                for r in resolvents:
                    if not r:
                        return True

                    if r not in clauses and r not in new:
                        new.append(r)

        if not new:
            return False

        clauses.extend(new)


clauses = [
    {"~P", "Q"},
    {"P"},
    {"~Q"}
]

if resolution(clauses):
    print("Goal is proved using Resolution")
else:
    print("Goal cannot be proved")