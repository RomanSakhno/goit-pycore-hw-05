# Завдання 4
# Консольний бот-помічник CLI з обробкою помилок через декоратор

def input_error(func):
    """
    Декоратор для обробки помилок введення користувача.
    Ловить KeyError, ValueError, IndexError і повертає дружнє повідомлення.
    """
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Enter user name."
        except KeyError:
            return "Contact not found."
        except Exception as e:
            return f"Unexpected error: {e}"
    return inner


def parse_input(user_input: str):
    cmd, *args = user_input.strip().split()
    return cmd.lower(), args


@input_error
def add_contact(args: list, contacts: dict) -> str:
    if len(args) < 2:
        raise ValueError()
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args: list, contacts: dict) -> str:
    if len(args) < 2:
        raise ValueError()
    name, new_phone = args
    if name not in contacts:
        raise KeyError()
    contacts[name] = new_phone
    return "Contact updated."


@input_error
def show_phone(args: list, contacts: dict) -> str:
    if len(args) < 1:
        raise IndexError()
    name = args[0]
    if name not in contacts:
        raise KeyError()
    return contacts[name]


@input_error
def show_all(contacts: dict) -> str:
    if not contacts:
        return "No contacts found."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ").strip()
        if not user_input:
            continue

        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()