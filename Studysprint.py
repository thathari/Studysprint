
import json
from pathlib import Path

DATA_FILE = Path("study_data.json")


def load_modules():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []


def save_modules(modules):
    DATA_FILE.write_text(json.dumps(modules, indent=4))


def show_modules(modules):
    if not modules:
        print("\nNo modules added yet.")
        return

    print("\nYour study modules:")
    for i, module in enumerate(modules, start=1):
        status = "Done" if module["completed"] else "Pending"
        print(f"{i}. {module['name']} [{status}]")


def add_module(modules):
    name = input("Enter subject or module name: ").strip()

    if not name:
        print("Module name cannot be empty.")
        return

    modules.append({
        "name": name,
        "completed": False
    })

    save_modules(modules)
    print(f"Added: {name}")


def complete_module(modules):
    show_modules(modules)

    if not modules:
        return

    try:
        number = int(input("\nEnter module number to complete: "))
        if 1 <= number <= len(modules):
            modules[number - 1]["completed"] = True
            save_modules(modules)
            print("Module completed!")
        else:
            print("Invalid module number.")
    except ValueError:
        print("Please enter a valid number.")


def show_progress(modules):
    total = len(modules)
    completed = sum(module["completed"] for module in modules)

    if total == 0:
        print("\nAdd some modules to track progress.")
        return

    percentage = completed / total * 100

    print(f"\nCompleted: {completed}/{total}")
    print(f"Progress: {percentage:.1f}%")


def main():
    modules = load_modules()

    while True:
        print("\n===== StudySprint =====")
        print("1. Add module")
        print("2. View modules")
        print("3. Complete module")
        print("4. View progress")
        print("5. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_module(modules)
        elif choice == "2":
            show_modules(modules)
        elif choice == "3":
            complete_module(modules)
        elif choice == "4":
            show_progress(modules)
        elif choice == "5":
            print("Keep studying. See you!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
  
