import sys

class Node:
    def __init__(self, val, frq):
        self.val = val
        self.frq = frq
        self.min_byte = val
        self.left = None
        self.right = None

def count_frequency(data):
    frequency = {}
    for i in data:
        frequency[i] = frequency.setdefault(i, 0) + 1

    return frequency

def build_tree(frequency):
    tree = []
    for i in frequency:
        tree.append(Node(i, frequency[i]))

    while len(tree)>1:
        tree.sort(key=lambda node: (node.frq, node.min_byte), reverse=True)
        leftNode = tree.pop()
        rightNode = tree.pop()
        tree.append(Node(None, leftNode.frq + rightNode.frq))
        tree[-1].min_byte = min(leftNode.min_byte, rightNode.min_byte)
        tree[-1].left = leftNode
        tree[-1].right = rightNode

    return tree

def extract_codes(node, code="", codes=None):
    if codes is None:
        codes = {}

    if not node.left and not node.right:
        codes[node.val] = code
    
    if node.left: 
        extract_codes(node.left, code + "0", codes) 
    if node.right:
        extract_codes(node.right, code + "1", codes)
    
    return codes

def encode(data, tree):
    if tree != []:
        codes = extract_codes(tree[0])
    else:
        print("File is empty")

    Scode = ""
    for i in data:
        Scode += codes[i]

    while len(Scode) % 8 != 0:
            Scode += "0"

    codeBytes = []
    j = 0
    for i in range(8,len(Scode)+1,8):
        codeBytes.append(int(Scode[j:i], 2))
        j = i

    return bytes(codeBytes)

def compress(input_path, output_path):
    with open(input_path, "rb") as file:
        data = file.read()

    frequency = count_frequency(data)
    tree = build_tree(frequency)
    encoded = encode(data, tree)

    header = f"HUF1\n{len(frequency)}\n"
    for i in sorted(frequency):
        header += f"{i} {frequency[i]}\n"
    header = header.encode("ascii")

    with open(output_path, "wb") as file:
            file.write(header)
            file.write(encoded)

    original = len(data)
    archive = len(header) + len(encoded)
    print(
        f"Original size: {original}\n"
        f"Archive size: {archive}"
    )
    if original == 0:
        print("Saved size: N/A")
    else:
        print(f"Saved size: {(100*(1 - archive/original)):.2f}%")

def decompress(input_path, output_path):
    pass

def main():
    if len(sys.argv) != 4:
        print("Invalid command usage!\n\n\tUsage: python huff.py <command: compress or decompress> <source_file_path> <destination_file_path>")
        sys.exit(1)

    if sys.argv[1] == "compress":
        compress(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "decompress":
        decompress(sys.argv[2], sys.argv[3])
    else:
        print("Invalid command usage!\n\n\tUsage: python huff.py <command: compress or decompress> <source_file_path> <destination_file_path>")
        sys.exit(1)

if __name__ == "__main__":
    main()