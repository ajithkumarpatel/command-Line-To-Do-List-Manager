# Command-Line To-Do List Manager

A simple yet powerful command-line todo list manager written in Python. Keep track of your tasks with ease!

## Features

- ✅ Add, view, edit, and delete tasks
- 📅 Set due dates for tasks (YYYY-MM-DD format)
- 🏷️ Mark tasks as completed or pending
- 💾 Automatic JSON file persistence
- 🔍 Filter tasks by status (All/Completed/Pending)
- 🎯 Clean, intuitive command-line interface

## Installation

1. Clone this repository:
```bash
git clone https://github.com/your-username/command-line-todo-manager.git
cd command-line-todo-manager
```

2. Make sure you have Python 3.x installed

## Usage

Run the todo manager:
```bash
python todo_manager.py
```

### Main Menu Options:
1. **Add task** - Create a new task with optional due date
2. **View tasks** - See your tasks with filtering options
3. **Manage tasks** - Edit, complete, or delete existing tasks
4. **Quit** - Exit the program

## Data Storage

Tasks are automatically saved to `tasks.json` in the same directory. The file format is human-readable JSON.

## File Structure

```
todo_manager.py  # Main Python script
tasks.json       # Task data storage (created automatically)
README.md        # This documentation
```

## Requirements

- Python 3.x
- No external dependencies required

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

This project is open source and available under the MIT License.
