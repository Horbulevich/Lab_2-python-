import os
import functions
import core


def get_all_todos():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(functions.FILEPATH):
        functions.write_todos([])
    return functions.get_todos()


def create_todo(text, deadline=""):
    core.add_todo(get_all_todos(), text, deadline)


def update_todo(number, text, deadline=None):
    core.edit_todo(get_all_todos(), number, text, deadline)


def finish_todo(number):
    return core.complete_todo(get_all_todos(), number)


def remove_todo(number):
    return core.delete_todo(get_all_todos(), number)


def get_count():
    return core.count_todos(get_all_todos())


def clear_all_todos():
    core.clear_todos(get_all_todos())


def make_backup():
    get_all_todos()
    return core.backup_todos()
