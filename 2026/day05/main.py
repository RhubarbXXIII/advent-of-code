from utils.run import run


def _press_button(button: str, input: str) -> str:
    if '*' in button:
        return str(int(input) * int(button[2:-1]))
    elif '/' in button:
        return str(int(input) // int(button[2:-1]))
    elif '->' in button:
        b_index = button.index('->') + 2
        return input.replace(button[1:b_index - 2], button[b_index:-1])
    elif 'oct' in button:
        return oct(int(input))[2:]
    elif 'bksp' in button:
        if len(input) == 1:
            return "0"
        
        return input[:-1]
    else:
        if input == "0":
            return button[1:-1]
        
        return input + button[1:-1]

def _press_all_buttons(buttons: list[str], inputs: set[str], iteration_count: int) -> set[str]:
    if iteration_count <= 0:
        return inputs
    
    outputs = set()
    for input in inputs.union(_press_all_buttons(buttons, inputs.copy(), iteration_count - 1)):
        for button in buttons:
            outputs.add(_press_button(button, input))

    return outputs

def part1(text: str) -> str:
    buttons = text.strip().split(' ')

    outputs = _press_all_buttons(buttons, set({"0"}), 3)
    
    return str(sum(int(output) for output in outputs))


def part2(text: str) -> str:
    buttons = text.strip().split(' ')

    numbers = set("0")
    numbers_checked = set()

    while numbers != numbers_checked:
        for input in numbers.copy():
            if input in numbers_checked:
                continue

            for button in buttons:
                output = _press_button(button, input)
                if len(output) <= 4:
                    numbers.add(output)

            numbers_checked.add(input)

    return str(sum(int(number) for number in numbers))


if __name__ == "__main__":
    run(part1, part2)
