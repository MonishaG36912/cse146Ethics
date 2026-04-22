"""
Huffman Coding - Greedy Algorithm for Optimal Prefix Codes

PROBLEM: Given a set of characters with frequencies, create binary codes
that minimize the total encoded length. Each character gets a unique binary code.

EXAMPLES:
- Characters: {a:5, b:9, c:12, d:13, e:16, f:45}
- Huffman creates a binary tree where frequent chars have shorter codes
- Total bits needed: significantly less than fixed-length encoding

KEY GREEDY INSIGHT: Repeatedly merge the two nodes with lowest frequency
to build an optimal tree structure.

ALGORITHM:
1. Create a leaf node for each character (frequency in heap)
2. While more than one node in heap:
   - Extract two nodes with minimum frequency
   - Create parent node with combined frequency
   - Add parent back to heap
3. Construct codes by traversing tree (left=0, right=1)

COMPLEXITY ANALYSIS:
- Time: O(n log n) where n is number of unique characters
        O(n) for building codes after tree construction
- Space: O(n) for the tree and code dictionary
- Optimal: Huffman codes are provably optimal for this problem

CORRECTNESS: Uses exchange argument - any other solution can be transformed
into Huffman's solution without increasing cost.
"""

import heapq
from collections import defaultdict, Counter

class HuffmanNode:
    """Node in Huffman tree."""
    
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char  # None for internal nodes
        self.left = left
        self.right = right
    
    def __lt__(self, other):
        """Comparison for heap (sort by frequency)."""
        return self.freq < other.freq


def build_huffman_tree(frequencies: dict) -> HuffmanNode:
    """
    Build Huffman tree from character frequencies.
    
    Args:
        frequencies: Dictionary mapping characters to frequencies
    
    Returns:
        Root node of Huffman tree
    """
    if not frequencies:
        return None
    
    # Create leaf nodes and add to heap
    heap = []
    for char, freq in frequencies.items():
        node = HuffmanNode(freq, char=char)
        heapq.heappush(heap, node)
    
    # Build tree by merging lowest frequency nodes
    while len(heap) > 1:
        # Extract two minimum frequency nodes
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        
        # Create parent node with combined frequency
        parent = HuffmanNode(left.freq + right.freq, left=left, right=right)
        
        # Add parent back to heap
        heapq.heappush(heap, parent)
    
    return heap[0]


def build_huffman_codes(root: HuffmanNode, code: str = "", codes: dict = None) -> dict:
    """
    Traverse Huffman tree to build binary codes for each character.
    
    Args:
        root: Root node of Huffman tree
        code: Current binary code being built
        codes: Dictionary to store character -> code mapping
    
    Returns:
        Dictionary mapping characters to binary codes
    """
    if codes is None:
        codes = {}
    
    if root is None:
        return codes
    
    # Leaf node: store the code
    if root.char is not None:
        codes[root.char] = code if code else "0"  # Handle single character case
    
    # Traverse left (0) and right (1)
    build_huffman_codes(root.left, code + "0", codes)
    build_huffman_codes(root.right, code + "1", codes)
    
    return codes


def huffman_encode(text: str) -> tuple:
    """
    Encode text using Huffman codes.
    
    Args:
        text: Text to encode
    
    Returns:
        Tuple of (encoded_bits, huffman_codes_dict)
    """
    if not text:
        return "", {}
    
    # Count character frequencies
    frequencies = Counter(text)
    
    # Build Huffman tree and codes
    root = build_huffman_tree(frequencies)
    codes = build_huffman_codes(root)
    
    # Encode the text
    encoded = ""
    for char in text:
        encoded += codes[char]
    
    return encoded, codes


def huffman_decode(encoded_bits: str, root: HuffmanNode) -> str:
    """
    Decode Huffman-encoded bits back to original text.
    
    Args:
        encoded_bits: Binary string to decode
        root: Root of Huffman tree
    
    Returns:
        Decoded text
    """
    if not encoded_bits or not root:
        return ""
    
    decoded = ""
    current = root
    
    # Single character case
    if root.char is not None:
        return root.char * len(encoded_bits)
    
    # Traverse tree following bits
    for bit in encoded_bits:
        # 0 = left, 1 = right
        current = current.left if bit == "0" else current.right
        
        # Reached a leaf: add character to decoded text
        if current.char is not None:
            decoded += current.char
            current = root
    
    return decoded


def calculate_compression(original_text: str) -> dict:
    """
    Calculate compression statistics for Huffman coding.
    
    Args:
        original_text: Original text
    
    Returns:
        Dictionary with compression statistics
    """
    frequencies = Counter(original_text)
    root = build_huffman_tree(frequencies)
    codes = build_huffman_codes(root)
    
    # Calculate sizes
    original_bits = len(original_text) * 8  # Assuming ASCII (8 bits per char)
    huffman_bits = sum(len(codes[char]) * freq 
                       for char, freq in frequencies.items())
    
    return {
        "original_bits": original_bits,
        "huffman_bits": huffman_bits,
        "compression_ratio": huffman_bits / original_bits,
        "space_saved_percent": (1 - huffman_bits / original_bits) * 100,
        "codes": codes
    }


if __name__ == "__main__":
    print("Huffman Coding Tests\n" + "=" * 50)
    
    # Test case 1: Simple example
    text1 = "this is an example for huffman encoding"
    print(f"\nTest 1: Basic encoding")
    print(f"Original text: '{text1}'")
    print(f"Length: {len(text1)} characters")
    
    encoded, codes = huffman_encode(text1)
    
    print(f"\nCharacter frequencies:")
    freq = Counter(text1)
    for char in sorted(freq.keys()):
        print(f"  '{char}': {freq[char]} -> code '{codes[char]}'")
    
    print(f"\nEncoded bits: {len(encoded)} bits")
    print(f"Original size (8-bit ASCII): {len(text1) * 8} bits")
    print(f"Compression ratio: {len(encoded) / (len(text1) * 8):.2%}")
    
    # Verify decoding
    root = build_huffman_tree(Counter(text1))
    decoded = huffman_decode(encoded, root)
    print(f"\nDecoding verification: {'✓ PASS' if decoded == text1 else '✗ FAIL'}")
    
    # Test case 2: Compression analysis
    print(f"\nTest 2: Compression Analysis")
    text2 = "aaaaabbbcc"
    stats = calculate_compression(text2)
    
    print(f"Text: '{text2}'")
    print(f"Original: {stats['original_bits']} bits")
    print(f"Huffman: {stats['huffman_bits']} bits")
    print(f"Compression: {stats['space_saved_percent']:.1f}% space saved")
    
    # Test case 3: Single character
    print(f"\nTest 3: Edge case - single character")
    text3 = "aaaa"
    encoded3, codes3 = huffman_encode(text3)
    print(f"Text: '{text3}'")
    print(f"Code for 'a': {codes3['a']}")
    print(f"✓ PASS" if encoded3 == "0" * len(text3) else "✗ FAIL")
