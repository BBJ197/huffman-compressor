# Huffman Compressor

This program is a file compression tool that uses Huffman coding to compress and decompress a single file. It assigns shorter codes to frequent bytes and longer codes to less frequent bytes in order to reduce storage space taken by large files.

## Requirements

- python 3

## Usage

Compress a file:

```
python3 huff.py compress <source_file_path> <destination_file_path>
```

Decompress a file:

```
python3 huff.py decompress <source_file_path> <destination_file_path>
```

## Testing

The test files are in the tests/ folder.

Compress a test file, then decompress it, and finally compare the result with the original. The restored file should be identical with the original one.

```
python3 huff.py compress tests/banana.txt tests/banana.huf
python3 huff.py decompress tests/banana.huf tests/banana.restored
cmp tests/banana.txt tests/banana.restored
```

On Windows, replace the comparison line with `fc /b tests\banana.txt tests\banana.restored`.

Decompress a damaged archive and then the program should show an error and create no output file.

```
python3 huff.py decompress tests/truncated.huf tests/truncated.restored
```

| Test file | What it checks | Expected result |
|---|---|---|
| empty.txt | Empty input | 7-byte archive, empty restored file |
| one_byte.txt | 1,000 copies of one byte | 15-byte archive with no payload, 1,000 bytes restored |
| banana.txt | Worked example | 24-byte archive, payload 9B 00 |
| abcd.txt | Tie rule with equal frequencies | 28-byte archive, payload 1B |
| all_bytes.bin | All 256 byte values | 1,691-byte archive, exact recovery |
| repetitive.txt | BANANA repeated 1,000 times | 1,156-byte archive, exact recovery |
| bad_signature.huf | Changed signature | Error: Invalid signature |
| missing_entry.huf | Removed table line | Error: Missing or invalid frequency table entry |
| truncated.huf | Removed last payload byte | Error: Compressed data is incomplete |

## Members

- Adonay Chilotu: UGR/9562/17
- Beamlak Bekele: UGR/6012/17