import math

tree = [
    [
        [10, 9],
        [14, 18]
    ],
    [
        [5, 4],
        [50, 3]
    ]
]

visited = []
pruned = []

def alpha_beta(node, depth, alpha, beta, maximizing):
    if isinstance(node, int):
        visited.append(node)
        return node

    if maximizing:
        value = -math.inf

        for i, child in enumerate(node):
            value = max(value, alpha_beta(child, depth + 1, alpha, beta, False))
            alpha = max(alpha, value)

            if alpha >= beta:
                pruned.extend(node[i + 1:])
                break

        return value

    else:
        value = math.inf

        for i, child in enumerate(node):
            value = min(value, alpha_beta(child, depth + 1, alpha, beta, True))
            beta = min(beta, value)

            if beta <= alpha:
                pruned.extend(node[i + 1:])
                break

        return value


root_value = alpha_beta(tree, 0, -math.inf, math.inf, True)

print("=" * 45)
print("       ALPHA-BETA PRUNING ALGORITHM")
print("=" * 45)

print("\nInitial Game Tree:")
print("Leaves: 10, 9, 14, 18, 5, 4, 50, 3")

print("\nEvaluated Leaf Nodes:")
print(visited)

print("\nPruned Nodes / Subtrees:")
print(pruned)

print("\nOptimal Root Node Value:")
print(root_value)

print("\nOptimal Path:")
print("MAX -> MIN -> MAX -> 10")


def display_tree():
    print("\n              GAME TREE")
    print("")

    print("                    MAX (10)")
    print("                   /        \\")
    print("                  /          \\ ")
    print("             MIN (10)       MIN (5) ")
    print("              /    \\         /    \\")
    print("             /      \\       /      \\")
    print("        MAX (10)  MAX (14) MAX (5) MAX (?)")
    print("          /  \\      /  \\    /  \\    /  \\")
    print("         10   9    14  18   5   4   50   3")
    print("                   X                   X")
    print("                PRUNED              PRUNED")

display_tree()


print("\n" + "=" * 45)
print("Name : SHRIHARI SUDHAKAR BADIGER")
print("USN  : 1BM25CS522")
print("=" * 45)