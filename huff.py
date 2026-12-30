with open("notes.txt", "rb") as file:
    data = file.read()

frequency = {}
for i in data:
    frequency[i] = frequency.setdefault(i, 0) + 1

class Node:
    def __init__(self, val, frq):
        self.val = val
        self.frq = frq
        self.min_byte = val
        self.left = None
        self.right = None
    
tree = []
for i in frequency:
    tree.append(Node(i, frequency[i]))

while len(tree)>1:
    tree.sort(key=lambda node: (node.frq, node.min_byte))
    leftNode = tree.pop(0)
    rightNode = tree.pop(0)
    tree.append(Node(None, leftNode.frq + rightNode.frq))
    tree[-1].min_byte = min(leftNode.min_byte, rightNode.min_byte)
    tree[-1].left = leftNode
    tree[-1].right = rightNode

codes = {}
def encode(node, cd = ""):
    if node.left is not None: 
        encode(node.left, cd + "0") 
    if node.right is not None:
        encode(node.right, cd + "1")
    if node.left is None and node.right is None:
        codes[node.val] = cd

if tree != []:
    encode(tree[-1])
else:
    print("File is empty")
Scode = ""
for i in data:
    Scode += codes[i]

codeByts = []
j = 0
while len(Scode) % 8 != 0:
    Scode += "0"
for i in range(8,len(Scode)+1,8):
    codeByts.append(int (Scode[j:i], 2))
    j = i
print (codeByts)