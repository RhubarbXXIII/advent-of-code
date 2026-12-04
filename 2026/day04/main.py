from typing import Optional

from utils.run import run


def _update_instruction(barcode: str, instruction: str) -> Optional[str]:
    new_instruction = ""

    for i in range(min(len(barcode), len(instruction))):

        # Both the same. Instruction already valid.
        if barcode[i] == instruction[i]:
            new_instruction += instruction[i]
            continue

        # Both different and legible. No valid instruction.
        if barcode[i] != '?' and instruction[i] != '?':
            return None

        # Instruction is legible, barcode is not. Instruction already valid.
        if barcode[i] == '?' and instruction[i] != '?':
            new_instruction += instruction[i]
            continue

        # Barcode is legible, instruction is not. Instruction has to be updated to remain valid.
        if barcode[i] != '?' and instruction[i] == '?':
            new_instruction += barcode[i]
            continue

        # Code is missing a case.
        assert False

    return new_instruction


def part1(text: str) -> str:
    barcodes = text.strip().splitlines()

    total_instruction_count = 0

    for barcode in barcodes:
        for instruction_length in range(1, len(barcode) + 1):
            instruction = '?' * instruction_length

            color_index = 0
            while color_index < len(barcode):
                if (instruction := _update_instruction(barcode[color_index:color_index + instruction_length], instruction)) is None:
                    break

                color_index += instruction_length

            if instruction != None:
                total_instruction_count += instruction_length
                break

    return str(total_instruction_count)


def part2(text: str) -> str:
    barcode = text.strip().replace('\n', '')

    for instruction_length in range(1, len(barcode) + 1):
        instruction = '?' * instruction_length

        color_index = 0
        while color_index < len(barcode):
            if (instruction := _update_instruction(barcode[color_index:color_index + instruction_length], instruction)) is None:
                break

            color_index += instruction_length

        if instruction != None:
            return str(instruction_length)

    assert False


if __name__ == "__main__":
    run(part1, part2)
