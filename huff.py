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

codes = {}

def code(node, cd = ""):
    if node.left is not None: 
        code(node.left, cd + "0") 
    if node.right is not None:
        code(node.right, cd + "1")
    if node.left is None and node.right is None:
        codes[node.val] = cd
code(tree[-1])

Scode = ""
for i in data:
    Scode += codes[i]
print (Scode)