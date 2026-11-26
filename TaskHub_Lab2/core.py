import shutil
from datetime import datetime
from pathlib import Path
import functions


def add_todo(todos, text, deadline=""):
    text = text.strip()
    if not text:
        raise ValueError("Введіть текст завдання")
    if any(t["text"].lower() == text.lower() for t in todos):
        raise ValueError("Таке завдання вже існує")
    if deadline:
        try:
            datetime.strptime(deadline, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Дата має бути у форматі РРРР-ММ-ДД")
    todos.append({"text": text, "completed": False, "deadline": deadline})
    functions.write_todos(todos)


def edit_todo(todos, number, new_text, deadline=None):
    if number < 1 or number > len(todos):
        raise IndexError("Такого завдання немає")
    new_text = new_text.strip()
    if not new_text:
        raise ValueError("Введіть новий текст")
    for i, todo in enumerate(todos):
        if i != number - 1 and todo["text"].lower() == new_text.lower():
            raise ValueError("Таке завдання вже існує")
    if deadline:
        try:
            datetime.strptime(deadline, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Дата має бути у форматі РРРР-ММ-ДД")
    todos[number - 1]["text"] = new_text
    if deadline is not None:
        todos[number - 1]["deadline"] = deadline
    functions.write_todos(todos)


def complete_todo(todos, number):
    if number < 1 or number > len(todos):
        raise IndexError("Такого завдання немає")
    todos[number - 1]["completed"] = not todos[number - 1]["completed"]
    functions.write_todos(todos)
    return todos[number - 1]["completed"]


def delete_todo(todos, number):
    if number < 1 or number > len(todos):
        raise IndexError("Такого завдання немає")
    item = todos.pop(number - 1)
    functions.write_todos(todos)
    return item


def count_todos(todos):
    return len(todos)


def clear_todos(todos):
    todos.clear()
    functions.write_todos(todos)


def backup_todos(filepath=functions.FILEPATH):
    source = Path(filepath)
    if not source.exists():
        functions.write_todos([])
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = source.with_name(f"{source.stem}-backup-{stamp}{source.suffix}")
    shutil.copy2(source, backup)
    return backup
