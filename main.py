import random

# Standard DES S-boxes (S1 - S8)
S_BOXES = [
    # S1
    [
        [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
        [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
        [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
        [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]
    ],
    # S2
    [
        [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
        [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
        [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
        [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]
    ],
    # S3
    [
        [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
        [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
        [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
        [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]
    ],
    # S4
    [
        [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
        [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
        [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
        [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]
    ],
    # S5
    [
        [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
        [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
        [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
        [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]
    ],
    # S6
    [
        [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
        [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
        [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
        [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]
    ],
    # S7
    [
        [4, 11, 2, 15, 14, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
        [13, 0, 11, 4, 7, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
        [1, 4, 11, 12, 13, 3, 7, 10, 14, 15, 6, 8, 0, 5, 9, 2],
        [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]
    ],
    # S8
    [
        [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
        [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
        [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
        [2, 1, 14, 7, 4, 10, 8, 15, 13, 12, 9, 0, 3, 5, 6, 11]
    ]
]


def print_s_boxes():
    print("\n=== USED S-BOX TABLES (S1 - S8) ===")
    for idx, box in enumerate(S_BOXES, 1):
        print(f"\nS{idx} Table:")
        print("Row | " + " ".join(f"{col:2d}" for col in range(16)))
        print("-" * 55)
        for row_idx, row in enumerate(box):
            print(f" {row_idx}  | " + " ".join(f"{val:2d}" for val in row))
    print("=" * 55)


def get_input_bits():
    print("Laboratory Work No. 4 (DES) - Task 2.7")
    print("Choose how to provide the 48-bit input sequence (B1..B8):")
    print("1 - Enter manually (48 bits)")
    print("2 - Generate randomly")
    print("3 - Use standard test example from the manual")

    choice = input("Your choice (1/2/3): ").strip()

    if choice == "1":
        while True:
            raw = input("Enter 48 bits (spaces allowed): ").replace(" ", "")
            if len(raw) == 48 and all(c in "01" for c in raw):
                return raw
            print(f"Error! Exactly 48 bits ('0' or '1') are required (entered: {len(raw)}).")
    elif choice == "3":
        # Example from section 3.3.2 of the manual
        return "011000010001011110111010100001100110010100100111"
    else:
        return "".join(random.choice("01") for _ in range(48))


def solve_task_2_7():
    bits_48 = get_input_bits()

    # 1. Display used S-box tables
    print_s_boxes()

    # 2. Split 48 bits into 8 blocks of 6 bits each
    blocks = [bits_48[i:i + 6] for i in range(0, 48, 6)]
    print("\n=== STEP 1: Splitting 48-bit input into 8 blocks (6 bits each) ===")
    for i, b in enumerate(blocks, 1):
        print(f"B{i} = {b}")

    # 3. Substitute each block using its corresponding S-box
    print("\n=== STEP 2: S-Box Substitution (S1..S8) ===")
    result_blocks = []

    for i, b in enumerate(blocks):
        s_num = i + 1
        # First and last bits determine the row (0..3)
        row_bits = b[0] + b[5]
        row = int(row_bits, 2)

        # Middle 4 bits determine the column (0..15)
        col_bits = b[1:5]
        col = int(col_bits, 2)

        # Lookup decimal value in the table
        decimal_val = S_BOXES[i][row][col]
        # Convert to 4-bit binary string
        binary_val = f"{decimal_val:04b}"
        result_blocks.append(binary_val)

        print(f"Block B{s_num} = {b}:")
        print(f"  -> Outer bits (Row):    '{b[0]}' and '{b[5]}' -> {row_bits} (decimal: {row})")
        print(f"  -> Middle bits (Col):   '{col_bits}' -> {col_bits} (decimal: {col})")
        print(f"  -> S{s_num}[{row}][{col}] = {decimal_val} -> binary (4 bits): {binary_val}")

    # 4. Final output
    final_32_bits = "".join(result_blocks)
    print("\n=== FINAL OUTPUT ===")
    print("Grouped (8 x 4 bits): " + " ".join(result_blocks))
    print("Concatenated (32 bits): " + final_32_bits)


if __name__ == "__main__":
    solve_task_2_7()