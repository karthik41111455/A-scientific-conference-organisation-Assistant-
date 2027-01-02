def read_choice(text, option_count):
    """Return the menu option number, or raise ValueError if the input is not valid."""
    text = text.strip()
    if text == "":
        raise ValueError("Please enter an option number.")
    if not text.isdigit():
        raise ValueError("Please enter a whole number.")
    choice = int(text)
    if choice < 1 or choice > option_count:
        raise ValueError(f"Please enter a number from 1 to {option_count}.")
    return choice


def run_menu():
    options = ["Exit"]
    while True:
        print("\nConference Organisation Assistant")
        for number, name in enumerate(options, start=1):
            print(f"{number}. {name}")
        try:
            choice = read_choice(input("Choose an option: "), len(options))
        except ValueError as error:
            print(error)
            continue
        if options[choice - 1] == "Exit":
            print("Goodbye.")
            break
