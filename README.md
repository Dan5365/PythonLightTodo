# ToDo App

Простое консольное приложение ToDo на Python.  
Изначально разработано для сборки в `.exe` через PyInstaller.

---

## Возможности

- Добавление задач с названием, описанием и статусом (выполнено / не выполнено)  
- Редактирование задач (название, описание, статус)  
- Удаление задач  
- Фильтрация задач по статусу: Все / Выполненные / Не выполненные  
- Изменение статуса задачи (выполнено/не выполнено)  
- Сохранение задач в JSON-файл (`tasks.json`)  

---

## Установка

1. Клонируйте репозиторий:

```bash
git clone https://github.com/yourusername/todo-app.git
cd todo-app
```

## (Опционально) Создайте виртуальное окружение:

python -m venv venv
# На Windows:
venv\Scripts\activate
# На Linux/macOS:
source venv/bin/activate

## Запуск приложения
### Через Python

```
python main.py
```
Как Windows-исполняемый файл (.exe)

Соберите .exe через PyInstaller:

```
pip install pyinstaller
pyinstaller --onefile main.py
```

После сборки исполняемый файл появится в папке dist/:
```
dist/main.exe
```

Запуск возможен двойным кликом или через командную строку:
```
dist\main.exe
```
```
Структура проекта
todo-app/
│
├─ main.py           # Главный скрипт приложения
├─ tasks/            # Папка с файлом tasks.json
│   └─ tasks.json
├─ README.md
└─ .gitignore
```

Использование

Приложение отображает простое меню в консоли:
```
=== Welcome to my ToDo App ===
Created by Danmur
1. Add task
2. Edit task
3. Delete task
4. Filter tasks
5. Show all tasks
6. Edit status of task
7. Exit
```

Следуйте подсказкам для управления задачами.

Примечания

Все задачи сохраняются в tasks/tasks.json.

ID задач автоматически обновляются при удалении.

Фильтрация позволяет отображать все задачи, только выполненные или только невыполненные.

Приложение удобно переносить как .exe для пользователей Windows.

Автор
**Danmur**
