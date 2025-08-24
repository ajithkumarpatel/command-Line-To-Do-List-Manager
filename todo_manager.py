#!/usr/bin/env python3
"""
Simple command-line todo list manager
Keeps track of tasks with JSON storage
"""

import json
from datetime import datetime

TASKS_FILE = "tasks.json"

def load_tasks():
    """Load tasks from file, return empty list if file doesn't exist"""
    try:
        with open(TASKS_FILE, 'r') as f:
            tasks = json.load(f)
            # Make sure all tasks have the right structure
            for task in tasks:
                if 'due_date' not in task:
                    task['due_date'] = ''
                if 'status' not in task:
                    task['status'] = 'Pending'
            return tasks
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Warning: Corrupted tasks file, starting fresh")
        return []

def save_tasks(tasks):
    """Save tasks to file"""
    try:
        with open(TASKS_FILE, 'w') as f:
            json.dump(tasks, f, indent=2)
    except Exception as e:
        print(f"Oops! Error saving tasks: {e}")

def add_task(tasks):
    """Add a new task"""
    print("\n--- Add New Task ---")
    
    desc = input("What's the task? ").strip()
    if not desc:
        print("Task can't be empty!")
        return
    
    due = input("Due date (YYYY-MM-DD) or just press Enter: ").strip()
    
    if due:
        try:
            datetime.strptime(due, '%Y-%m-%d')
        except ValueError:
            print("Date format should be YYYY-MM-DD")
            return
    
    new_task = {
        'description': desc,
        'due_date': due,
        'status': 'Pending'
    }
    
    tasks.append(new_task)
    save_tasks(tasks)
    print("✓ Task added!")

def show_tasks(tasks, filter_type='All'):
    """Show tasks with optional filter"""
    if not tasks:
        print("No tasks yet!")
        return
    
    # Filter tasks if needed
    if filter_type == 'Completed':
        filtered = [t for t in tasks if t['status'] == 'Completed']
    elif filter_type == 'Pending':
        filtered = [t for t in tasks if t['status'] == 'Pending']
    else:
        filtered = tasks
    
    if not filtered:
        print(f"No {filter_type.lower()} tasks")
        return
    
    print(f"\n--- {filter_type} Tasks ---")
    print("-" * 50)
    print(f"{'#':<2} {'Status':<9} {'Due':<10} {'Task'}")
    print("-" * 50)
    
    for i, task in enumerate(filtered, 1):
        status = task['status']
        due = task['due_date'] if task['due_date'] else '-'
        desc = task['description']
        print(f"{i:<2} {status:<9} {due:<10} {desc}")

def complete_task(tasks, task_num):
    """Mark task as completed"""
    if 1 <= task_num <= len(tasks):
        tasks[task_num - 1]['status'] = 'Completed'
        save_tasks(tasks)
        print("Task completed!")
    else:
        print("Invalid task number")

def modify_task(tasks, task_num):
    """Edit task details"""
    if not (1 <= task_num <= len(tasks)):
        print("Invalid task number")
        return
    
    task = tasks[task_num - 1]
    
    print(f"\nEditing: {task['description']}")
    print("1. Change description")
    print("2. Change due date")
    print("3. Never mind")
    
    try:
        choice = int(input("Choose (1-3): "))
        
        if choice == 1:
            new_desc = input("New description: ").strip()
            if new_desc:
                task['description'] = new_desc
                save_tasks(tasks)
                print("Description updated")
            else:
                print("Description can't be empty")
        
        elif choice == 2:
            new_due = input("New due date (YYYY-MM-DD) or Enter to remove: ").strip()
            if new_due:
                try:
                    datetime.strptime(new_due, '%Y-%m-%d')
                    task['due_date'] = new_due
                    save_tasks(tasks)
                    print("Due date updated")
                except ValueError:
                    print("Use YYYY-MM-DD format")
            else:
                task['due_date'] = ''
                save_tasks(tasks)
                print("Due date removed")
        
        elif choice == 3:
            print("Cancelled")
        
        else:
            print("Invalid choice")
    
    except ValueError:
        print("Please enter a number")

def remove_task(tasks, task_num):
    """Delete a task"""
    if 1 <= task_num <= len(tasks):
        removed = tasks.pop(task_num - 1)
        save_tasks(tasks)
        print(f"Deleted: {removed['description']}")
    else:
        print("Invalid task number")

def task_management(tasks):
    """Main task management menu"""
    if not tasks:
        print("No tasks to manage")
        return
    
    show_tasks(tasks, 'All')
    
    try:
        task_num = int(input("\nWhich task? (0 to cancel): "))
        
        if task_num == 0:
            return
        
        if not (1 <= task_num <= len(tasks)):
            print("Invalid task number")
            return
        
        task = tasks[task_num - 1]
        print(f"\nManaging: {task['description']}")
        print("1. Edit task")
        print("2. Mark completed")
        print("3. Delete task")
        print("4. Cancel")
        
        choice = int(input("What to do? (1-4): "))
        
        if choice == 1:
            modify_task(tasks, task_num)
        elif choice == 2:
            complete_task(tasks, task_num)
        elif choice == 3:
            remove_task(tasks, task_num)
        elif choice == 4:
            print("Cancelled")
        else:
            print("Invalid choice")
    
    except ValueError:
        print("Please enter a number")

def view_menu(tasks):
    """Task viewing menu"""
    print("\n--- View Tasks ---")
    print("1. All tasks")
    print("2. Completed tasks")
    print("3. Pending tasks")
    print("4. Back")
    
    try:
        choice = int(input("Show: "))
        
        if choice == 1:
            show_tasks(tasks, 'All')
        elif choice == 2:
            show_tasks(tasks, 'Completed')
        elif choice == 3:
            show_tasks(tasks, 'Pending')
        elif choice == 4:
            return
        else:
            print("Invalid choice")
    
    except ValueError:
        print("Please enter a number")

def show_welcome():
    """Show welcome message"""
    print("=" * 40)
    print("    TODO LIST MANAGER")
    print("=" * 40)
    print("Keep track of your tasks")
    print("Data saved to tasks.json")
    print("=" * 40)

def main():
    """Main program loop"""
    tasks = load_tasks()
    show_welcome()
    
    while True:
        print("\n--- MAIN MENU ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Manage tasks")
        print("4. Quit")
        
        try:
            choice = int(input("Choose (1-4): "))
            
            if choice == 1:
                add_task(tasks)
            elif choice == 2:
                view_menu(tasks)
            elif choice == 3:
                task_management(tasks)
            elif choice == 4:
                print("Goodbye!")
                break
            else:
                print("Please choose 1-4")
        
        except ValueError:
            print("Please enter a number")

if __name__ == "__main__":
    main()
