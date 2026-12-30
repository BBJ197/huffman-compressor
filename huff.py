with open("notes.txt", "rb") as f:
    data = f.read()

f = {}
for i in data:
    f[i] = f.setdefault(i, 0) + 1

class Node:
    def __init__(self, val, frq):
        self.val = val
        self.frq = frq
        self.min_byte = val
        self.left = None
        self.right = None
    
tree = []
for i in f:
    tree.append(Node(i, f[i]))

while len(tree)>1:
    tree.sort(key=lambda node: (node.frq, node.min_byte))
    leftNode = tree.pop(0)
    rightNode = tree.pop(0)
    tree.append(Node(None, leftNode.frq + rightNode.frq))
    tree[-1].min_byte = min(leftNode.min_byte, rightNode.min_byte)
    tree[-1].left = leftNode
    tree[-1].right = rightNode

for i in tree:
    print(i.val, i.frq)