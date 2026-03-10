from colorama import Fore, Style


def display(text, color=None):
    if color:
        print(color + text + Style.RESET_ALL)
    else:
        print(text)


def get_input(prompt, valid_options=None):
    while True:
        answer = input(prompt).strip().lower()
        if valid_options is None or answer in valid_options:
            return answer
        display(f"Invalid option. Choose from: {valid_options}", Fore.RED)
