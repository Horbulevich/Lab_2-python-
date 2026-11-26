import os
import functions
import core


def main():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(functions.FILEPATH):
        functions.write_todos([])
    todos = functions.get_todos()
    print("Команди: add текст, show, edit номер, delete номер, done номер, exit")
    while True:
        parts = input("TaskHub > ").strip().split(maxsplit=1)
        if not parts:
            print("Введіть команду")
            continue
        command = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else ""
        try:
            if command == "add":
                deadline = input("Термін (РРРР-ММ-ДД) або Enter: ").strip()
                core.add_todo(todos, arg, deadline)
                print("Додано")
            elif command == "show":
                for n, t in enumerate(todos, 1):
                    mark = "✓" if t["completed"] else " "
                    print(f"{n}. [{mark}] {t['text']} | до: {t.get('deadline', '')}")
            elif command == "edit":
                n = int(arg)
                text = input("Новий текст: ")
                date = input("Новий термін або Enter: ").strip()
                core.edit_todo(todos, n, text, date or None)
                print("Змінено")
            elif command == "delete":
                print("Видалено:", core.delete_todo(todos, int(arg))["text"])
            elif command == "done":
                print("Статус змінено:", core.complete_todo(todos, int(arg)))
            elif command == "exit":
                break
            else:
                print("Невідома команда")
        except (ValueError, IndexError) as error:
            print(error)


if __name__ == "__main__":
    main()
