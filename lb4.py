class Node:
    def __init__(self, value):
        self.value = value
        self.children = []

    def add_child(self, child_node):
        self.children.append(child_node)


root = Node("A")
B = Node("B")
C = Node("C")
D = Node("D")
E = Node("E")
F = Node("F")
G = Node("G")
H = Node("H")
I = Node("I")
J = Node("J")


root.add_child(B)
root.add_child(C)
root.add_child(D)
B.add_child(E)
B.add_child(F)
E.add_child(J)
F.add_child(J)
C.add_child(G)
C.add_child(F)
D.add_child(H)
D.add_child(I)


def dfs(node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    result = [node.value]

    for child in node.children:
        if child not in visited:
           result += dfs(child, visited)
    return result

print(dfs(root))


def bfs():
    visited = set()
    queue = [root]
    result = []

    while len(queue) > 0:
        node = queue.pop(0)
        if node not in visited:
            result.append(node.value)
            visited.add(node)
            for child in node.children:
                if child not in visited:
                    queue.append(child)

    return result

print(bfs())
