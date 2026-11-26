import FreeSimpleGUI as sg
from web.controller import (
    get_all_todos, create_todo, update_todo, finish_todo,
    remove_todo, get_count, clear_all_todos, make_backup
)


def render_app():
    sg.theme("SystemDefault")
    layout = [
        [sg.Text("TaskHub — список завдань", font=("Arial", 16, "bold"))],
        [sg.Text("Завдання", size=(16, 1)), sg.Input(key="-TEXT-", expand_x=True)],
        [sg.Text("Термін (РРРР-ММ-ДД)", size=(16, 1)),
         sg.Input(key="-DATE-", size=(20, 1)), sg.Button("Додати", key="-ADD-")],
        [sg.HorizontalSeparator()],
        [sg.Text("Пошук"), sg.Input(key="-SEARCH-", expand_x=True),
         sg.Button("Знайти", key="-SEARCH-BTN-"), sg.Button("Показати всі", key="-SHOW-")],
        [sg.Listbox(values=[], key="-TODOS-", size=(75, 12), enable_events=True,
                    select_mode=sg.LISTBOX_SELECT_MODE_SINGLE, expand_x=True)],
        [sg.Button("Редагувати", key="-EDIT-"),
         sg.Button("Виконано / повернути", key="-DONE-"),
         sg.Button("Видалити", key="-DELETE-")],
        [sg.Button("Кількість", key="-COUNT-"),
         sg.Button("Очистити список", key="-CLEAR-"),
         sg.Button("Резервна копія", key="-BACKUP-"),
         sg.Button("Вихід", key="-EXIT-")],
        [sg.Text("Виберіть завдання у списку, щоб завантажити його в поля.",
                 text_color="gray", key="-INFO-")]
    ]
    window = sg.Window("TaskHub", layout, size=(760, 540), resizable=True, finalize=True)
    todos = get_all_todos()
    visible_indexes = []

    def refresh(search=""):
        nonlocal todos, visible_indexes
        todos = get_all_todos()
        visible_indexes = []
        rows = []
        for i, todo in enumerate(todos):
            if search.lower() in todo["text"].lower():
                mark = "✓" if todo["completed"] else " "
                deadline = todo.get("deadline", "") or "без терміну"
                rows.append(f"{i + 1}. [{mark}] {todo['text']} | до: {deadline}")
                visible_indexes.append(i)
        window["-TODOS-"].update(values=rows)
        window["-TEXT-"].update("")
        window["-DATE-"].update("")

    refresh()
    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, "-EXIT-"):
            break

        if event == "-TODOS-":
            selected = window["-TODOS-"].get_indexes()
            if selected:
                i = visible_indexes[selected[0]]
                window["-TEXT-"].update(todos[i]["text"])
                window["-DATE-"].update(todos[i].get("deadline", ""))
                window["-INFO-"].update(f"Вибрано завдання №{i + 1}")

        elif event == "-ADD-":
            try:
                create_todo(values["-TEXT-"], values["-DATE-"].strip())
            except ValueError as error:
                sg.popup_error(str(error))
            else:
                refresh(values["-SEARCH-"].strip())
                sg.popup("Завдання додано")

        elif event == "-EDIT-":
            selected = window["-TODOS-"].get_indexes()
            if not selected:
                sg.popup_error("Спочатку виберіть завдання зі списку")
                continue
            i = visible_indexes[selected[0]]
            try:
                update_todo(i + 1, values["-TEXT-"], values["-DATE-"].strip())
            except (ValueError, IndexError) as error:
                sg.popup_error(str(error))
            else:
                refresh(values["-SEARCH-"].strip())
                sg.popup("Завдання змінено")

        elif event == "-DONE-":
            selected = window["-TODOS-"].get_indexes()
            if not selected:
                sg.popup_error("Спочатку виберіть завдання зі списку")
                continue
            i = visible_indexes[selected[0]]
            try:
                done = finish_todo(i + 1)
            except IndexError as error:
                sg.popup_error(str(error))
            else:
                refresh(values["-SEARCH-"].strip())
                sg.popup("Завдання виконано" if done else "Завдання знову активне")

        elif event == "-DELETE-":
            selected = window["-TODOS-"].get_indexes()
            if not selected:
                sg.popup_error("Спочатку виберіть завдання зі списку")
                continue
            i = visible_indexes[selected[0]]
            if sg.popup_yes_no("Видалити вибране завдання?") == "Yes":
                try:
                    remove_todo(i + 1)
                except IndexError as error:
                    sg.popup_error(str(error))
                else:
                    refresh(values["-SEARCH-"].strip())

        elif event == "-SEARCH-BTN-":
            refresh(values["-SEARCH-"].strip())

        elif event == "-SHOW-":
            window["-SEARCH-"].update("")
            refresh()

        elif event == "-COUNT-":
            sg.popup(f"Кількість завдань: {get_count()}")

        elif event == "-CLEAR-":
            if sg.popup_yes_no("Точно очистити весь список?") == "Yes":
                clear_all_todos()
                window["-SEARCH-"].update("")
                refresh()
                sg.popup("Список очищено")

        elif event == "-BACKUP-":
            try:
                path = make_backup()
                sg.popup(f"Резервну копію створено:\n{path}")
            except OSError as error:
                sg.popup_error(str(error))

    window.close()
