import json
from typing import Dict, List, Tuple

from eth_abi import encode
from eth_utils import keccak

DEFAULT_AMOUNT = int(25e18) # 25 tokens
DEFAULT_INPUT = {
    "values": {
        "0": {
            "0": "0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266",
            "1": DEFAULT_AMOUNT,
        },
        "1": {
            "0": "0x70997970C51812dc3A010C7d01b50e0d17dc79C8",
            "1": DEFAULT_AMOUNT,
        },
        "2": {
            "0": "0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC",
            "1": DEFAULT_AMOUNT,
        },
        "3": {
            "0": "0x90F79bf6EB2c4f870365E785982E1f101E93b906",
            "1": DEFAULT_AMOUNT,
        },
        "4": {
            "0": "0x15d34AAf54267DB7D7c367839AAf71A00a2C6A65",
            "1": DEFAULT_AMOUNT,
        },
        "5": {
            "0": "0x9965507D1a55bcC2695C58ba16FB37d819B0A4dc",
            "1": DEFAULT_AMOUNT,
        },
        "6": {
            "0": "0x976EA74026E726554dB657fA54763abd0C3a0aa9",
            "1": DEFAULT_AMOUNT,
        },
        "7": {
            "0": "0x14dC79964da2C08b23698B3D3cc7Ca32193d9955",
            "1": DEFAULT_AMOUNT,
        },
    }
}


def hash_pair(a: bytes, b: bytes) -> bytes:
    """Hash two bytes32 values in order."""
    # Sort the hashes before concatenating
    return keccak(min(a, b) + max(a, b))


def generate_leaf(address: str, amount: str) -> bytes:
    """Generate a leaf node by encoding and hashing address and amount."""
    # Create an array of bytes32 matching Solidity's approach
    data = []

    # Handle address: bytes32(uint256(uint160(address)))
    address_int = int(address, 16)  # Convert hex address to int
    address_bytes32 = address_int.to_bytes(32, "big", signed=False)
    data.append(address_bytes32)

    # Handle amount: bytes32(amount)
    amount_int = int(amount)
    amount_bytes32 = amount_int.to_bytes(32, "big", signed=False)
    data.append(amount_bytes32)

    encoded = encode(["bytes32[]"], [data])
    encoded = encoded[64:]
    first_hash = keccak(encoded)
    return keccak(first_hash)


def get_merkle_root(leaves: List[bytes]) -> bytes:
    """Calculate Merkle root from list of leaves."""
    if not leaves:
        return keccak(b"")

    layer = leaves
    while len(layer) > 1:
        # Duplicate last element if odd number
        if len(layer) % 2 == 1:
            layer.append(layer[-1]) # Duplicate last element, [A, B, C] becomes [A, B, C, C]

        # Combine pairs
        next_layer = []
        for i in range(0, len(layer), 2):
            next_layer.append(hash_pair(layer[i], layer[i + 1]))
        layer = next_layer

    return layer[0] # When only one hash remains, that's the Merkle root.


def get_proof(leaves: List[bytes], index: int) -> List[str]:
    """Generate Merkle proof for leaf at given index."""
    if not leaves:
        return []

    proof = []
    layer = leaves
    target_idx = index

    while len(layer) > 1:
        if len(layer) % 2 == 1:
            layer.append(layer[-1])

        next_layer = []
        for i in range(0, len(layer), 2):
            if i == target_idx - (target_idx % 2):
                # Add sibling to proof
                proof.append("0x" + layer[i + (1 - (target_idx % 2))].hex())
            next_layer.append(hash_pair(layer[i], layer[i + 1]))

        layer = next_layer
        target_idx = target_idx // 2

    return proof


def generate_merkle_tree(input_data: Dict | None = None) -> Tuple[List[Dict], bytes]:
    """Generate complete Merkle tree data structure from input data."""
    if input_data is None:
        input_data = DEFAULT_INPUT

    # Extract and sort leaves
    leaves = []
    inputs = []

    for i in range(len(input_data["values"])):
        address = input_data["values"][str(i)]["0"]
        amount = input_data["values"][str(i)]["1"]
        leaf = generate_leaf(address, amount)
        leaves.append(leaf)
        inputs.append([address, amount])

    # Calculate root
    root = get_merkle_root(leaves)
    root_hex = "0x" + root.hex()

    # Generate output for each leaf
    output = []
    for i in range(len(leaves)):
        entry = {
            "inputs": inputs[i],
            "proof": get_proof(leaves.copy(), i),
            "root": root_hex,
            "leaf": "0x" + leaves[i].hex(),
        }
        output.append(entry)

    return output, root


def cli_run():
    output, root = generate_merkle_tree()

    with open("merkle_output.json", "w") as f:
        json.dump(output, f, indent=4)

    print("Merkle tree data written to merkle_output.json")
    print(f"Merkle root: {output[0]['root']}")


def moccasin_main():
    cli_run()


if __name__ == "__main__":
    cli_run()