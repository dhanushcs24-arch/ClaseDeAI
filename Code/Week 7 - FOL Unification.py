def unify(x, y, subst):

    if x == y:
        return subst

    if x in ['x', 'y', 'z']:
        subst[x] = y
        return subst

    if y in ['x', 'y', 'z']:
        subst[y] = x
        return subst

    return None


def unification(p1, p2):

    if p1[0] != p2[0]:
        return None

    if len(p1) != len(p2):
        return None

    subst = {}

    for i in range(1, len(p1)):
        subst = unify(p1[i], p2[i], subst)

        if subst is None:
            return "Failure"

    return subst


A = ("Eats", "x", "Apple")
B = ("Eats", "Riya", "y")

result = unification(A, B)

print("Expression A:", A)
print("Expression B:", B)

if result == "Failure" or result is None:
    print("Unification Failed")
else:
    print("Substitution:", result)

    print("Unified Expression: Eats(Riya, Apple)")

print("Name: Dhanush  USN: 1WN25CS091")
    