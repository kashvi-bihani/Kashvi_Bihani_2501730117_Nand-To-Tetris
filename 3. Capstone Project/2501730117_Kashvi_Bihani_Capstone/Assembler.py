
import sys
import os

# Predefined symbols in the Hack computer
SYMBOLS = {
    "SP": 0,
    "LCL": 1,
    "ARG": 2,
    "THIS": 3,
    "THAT": 4,
    "R0": 0,
    "R1": 1,
    "R2": 2,
    "R3": 3,
    "R4": 4,
    "R5": 5,
    "R6": 6,
    "R7": 7,
    "R8": 8,
    "R9": 9,
    "R10": 10,
    "R11": 11,
    "R12": 12,
    "R13": 13,
    "R14": 14,
    "R15": 15,
    "SCREEN": 16384,
    "KBD": 24576
}

# Hack C-instruction computation codes
COMP = {
    "0": "0101010",
    "1": "0111111",
    "-1": "0111010",
    "D": "0001100",
    "A": "0110000",
    "M": "1110000",
    "!D": "0001101",
    "!A": "0110001",
    "!M": "1110001",
    "-D": "0001111",
    "-A": "0110011",
    "-M": "1110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "M+1": "1110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "M-1": "1110010",
    "D+A": "0000010",
    "D+M": "1000010",
    "D-A": "0010011",
    "D-M": "1010011",
    "A-D": "0000111",
    "M-D": "1000111",
    "D&A": "0000000",
    "D&M": "1000000",
    "D|A": "0010101",
    "D|M": "1010101"
}

DEST = {
    "": "000",
    "M": "001",
    "D": "010",
    "MD": "011",
    "DM": "011",
    "A": "100",
    "AM": "101",
    "MA": "101",
    "AD": "110",
    "DA": "110",
    "AMD": "111",
    "ADM": "111"
}

JUMP = {
    "": "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111"
}


def clean_lines(filename):
    """Remove comments and blank lines."""
    lines = []

    with open(filename, "r") as file:
        for line in file:
            line = line.split("//")[0].strip()
            if line:
                lines.append(line)

    return lines


def first_pass(lines):
    """Find labels and their ROM addresses."""
    symbols = SYMBOLS.copy()
    rom_address = 0

    for line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]

            if label in symbols:
                print(f"Warning: Duplicate label '{label}'")
            else:
                symbols[label] = rom_address
        else:
            rom_address += 1

    return symbols


def second_pass(lines, symbols):
    """Convert instructions into 16-bit binary."""
    machine_code = []
    next_variable = 16

    for line in lines:
        # Skip labels
        if line.startswith("(") and line.endswith(")"):
            continue

        # A-instruction
        if line.startswith("@"):
            symbol = line[1:]

            if symbol.isdigit():
                address = int(symbol)
            else:
                if symbol not in symbols:
                    symbols[symbol] = next_variable
                    next_variable += 1

                address = symbols[symbol]

            if address < 0 or address > 32767:
                raise ValueError(f"Invalid A-instruction address: {line}")

            machine_code.append(format(address, "016b"))

        # C-instruction
        else:
            instruction = line.replace(" ", "")

            dest = ""
            jump = ""

            if "=" in instruction:
                dest, instruction = instruction.split("=")

            if ";" in instruction:
                instruction, jump = instruction.split(";")

            if instruction not in COMP:
                raise ValueError(f"Invalid comp instruction: {line}")

            if dest not in DEST:
                raise ValueError(f"Invalid dest instruction: {line}")

            if jump not in JUMP:
                raise ValueError(f"Invalid jump instruction: {line}")

            binary = "111" + COMP[instruction] + DEST[dest] + JUMP[jump]
            machine_code.append(binary)

    return machine_code


def assemble(filename):
    lines = clean_lines(filename)
    symbols = first_pass(lines)
    machine_code = second_pass(lines, symbols)

    output_file = os.path.splitext(filename)[0] + ".hack"

    with open(output_file, "w") as file:
        for instruction in machine_code:
            file.write(instruction + "\n")

    print(f"Assembly successful!")
    print(f"Output file: {output_file}")
    print(f"Instructions generated: {len(machine_code)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python assembler.py filename.asm")
    else:
        try:
            assemble(sys.argv[1])
        except Exception as error:
            print(f"Assembler error: {error}")
