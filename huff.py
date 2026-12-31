import sys
import math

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

def decode(payload, frequency):
    data = bytearray()
    root = build_tree(frequency)[0]
    cur_node = root

    for byte in payload:
        for bit in format(byte, "08b"):
            if bit == "0":
                cur_node = cur_node.left
            elif bit == "1":
                cur_node = cur_node.right

            if not cur_node.left and not cur_node.right:
                data.append(cur_node.val)
                cur_node = root

    return data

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
    with open(input_path, "rb") as file:
            if file.readline() != b"HUF1\n": 
                raise ValueError("Unable to decompress file!\n\n\tReason: Invalid signature")

            count = file.readline()[:-1]
            if not count.isdigit() or int(count) > 256:
                raise ValueError("Unable to decompress file!\n\n\tReason: Invalid symbol count")
            
            count = int(count)

            frequency = {}
            last = -1
            for i in range(count):
                line = file.readline()
                if not line.endswith(b"\n"):
                    raise ValueError("Unable to decompress file!\n\n\tReason: Missing or invalid frequency table entry")

                line = line[:-1].split(b" ")
                if not len(line) == 2 or not line[0].isdigit() or not line[1].isdigit():
                    raise ValueError("Unable to decompress file!\n\n\tReason: Missing or invalid frequency table entry")
        
                byte = int(line[0])
                freq = int(line[1])

                if last >= byte or byte > 255 or freq == 0:
                    raise ValueError("Unable to decompress file!\n\n\tReason: Invalid byte value or frequency")

                frequency[byte] = freq
                last = byte

            payload = file.read()

            if count == 0:
                if not payload == b"":
                    raise ValueError("Unable to decompress file!\n\n\tReason: Unexpected data after header")

                data = payload
            elif count == 1:
                if not payload == b"":
                    raise ValueError("Unable to decompress file!\n\n\tReason: Unexpected data after header")

                byte = list(frequency)[0]
                freq = frequency[byte]
                data = freq * bytes([byte])

            else:
                data = decode(payload, frequency)
                total = sum(frequency.values())
                if len(data) < total:
                    raise ValueError("Unable to decompress file!\n\n\tReason: Compressed data is incomplete")

                codes = extract_codes(build_tree(frequency)[0])
                correct_length = 0
                for code in codes:
                    correct_length += len(codes[code]) * frequency[code]

                correct_length = math.ceil(correct_length / 8)

                if len(payload) > correct_length:
                    raise ValueError("Unable to decompress file!\n\n\tReason: Invalid compressed data")
                
                data = data[:total]

            with open(output_path, "wb") as file2:
                file2.write(data)

def main():
    if len(sys.argv) != 4:
        print("Invalid command usage!\n\n\tUsage: python huff.py <command: compress or decompress> <source_file_path> <destination_file_path>")
        sys.exit(1)

    try: 
        if sys.argv[1] == "compress":
            compress(sys.argv[2], sys.argv[3])
        elif sys.argv[1] == "decompress":
            decompress(sys.argv[2], sys.argv[3])
        else:
            raise ValueError("Invalid command usage!\n\n\tUsage: python huff.py <command: compress or decompress> <source_file_path> <destination_file_path>")
    except(ValueError, OSError) as error:
        print(error)
        sys.exit(1)

if __name__ == "__main__":
    main()