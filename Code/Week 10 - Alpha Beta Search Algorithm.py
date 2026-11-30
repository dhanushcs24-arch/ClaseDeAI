levels = {0: [], 1: [], 2: [], 3: []}
pruned = []

def get_leaves(node):
    if isinstance(node, int):
        return [node]
    leaves = []
    for child in node:
        leaves.extend(get_leaves(child))
    return leaves


def alpha_beta(node, alpha, beta, maximizing, level=0):

    if isinstance(node, int):
        return node

    if maximizing:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alpha_beta(child, alpha, beta, False, level + 1))
            alpha = max(alpha, value)

            if alpha >= beta:
                for remaining in node[i+1:]:
                    pruned.extend(get_leaves(remaining))
                break

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alpha_beta(child, alpha, beta, True, level + 1))
            beta = min(beta, value)

            if beta <= alpha:
                for remaining in node[i+1:]:
                    pruned.extend(get_leaves(remaining))
                break

    levels[level].append(value)
    return value


tree = [[[10, 9], [14, 18]], [[5, 4], [50, 3]]]

result = alpha_beta(tree, float('-inf'), float('inf'), True)
print("Calculated values at each level:\n")

for level in range(4):

    if level == 0:
        name = "MAXIMUM ALPHA"
    elif level == 1:
        name = "MINIMUM BETA"
    elif level == 2:
        name = "MAXIMUM ALPHA"
    else:
        name = "Leaf Nodes"

    if level == 3:
        all_leaves = get_leaves(tree)
        print("Leaf Nodes: Lvl 3: ", all_leaves)
        print("Pruned Leaf Nodes:", pruned)
    else:
        print("Lvl", level, ":", levels[level], f"\t\t({name})")

print("\nRoot value:", result)


print("Dhanush, 1WN24CS091")