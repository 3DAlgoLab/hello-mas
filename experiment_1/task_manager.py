#!/usr/bin/env python3
"""
Enhanced Task Manager CLI
Implemented based on TODO.md for the multi-agent experiment.
"""

import json
import sys
import argparse
import shutil
import os
from datetime import datetime, date
from typing import List, Dict, Optional
from rich.console import Console
from rich.table import Table


class Task:
    def __init__(self, title: str, priority: str = "medium", due_date: Optional[str] = None):
        self.title = title
        self.priority = priority.lower()
        self.due_date = due_date
        self.completed = False
        self.created_at = datetime.now().isoformat()

    def to_dict(self) -> Dict:
        return {
            "title": self.title,
            "priority": self.priority,
            "due_date": self.due_date,
            "completed": self.completed,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'Task':
        task = cls(
            data["title"], 
            data.get("priority", "medium"), 
            data.get("due_date")
        )
        task.completed = data.get("completed", False)
        task.created_at = data.get("created_at", datetime.now().isoformat())
        return task

    def is_overdue(self) -> bool:
        """Check if task is overdue."""
        if self.completed or not self.due_date:
            return False
        try:
            due_str = self.due_date
            if "T" in due_str:
                due_date = datetime.fromisoformat(due_str).date()
            else:
                due_date = datetime.strptime(due_str, "%Y-%m-%d").date()
            return due_date < date.today()
        except (ValueError, TypeError):
            return False

    def __str__(self) -> str:
        status = "✓" if self.completed else "○"
        prio = self.priority.upper()[0]
        due_str = f" (due {self.due_date})" if self.due_date else ""
        overdue_str = " [OVERDUE]" if self.is_overdue() else ""
        return f"{status} {self.title} [{prio}]{due_str}{overdue_str}"


class TaskManager:
    def __init__(self, filename: str = "tasks.json"):
        self.filename = filename
        self.tasks: List[Task] = []
        self.load_tasks()

    def load_tasks(self):
        """Load tasks from JSON file."""
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                self.tasks = [Task.from_dict(task) for task in data]
        except (FileNotFoundError, json.JSONDecodeError, KeyError):
            self.tasks = []

    def save_tasks(self):
        """Save tasks to JSON file with backup."""
        try:
            if os.path.exists(self.filename):
                backup_file = f"{self.filename}.bak"
                shutil.copy2(self.filename, backup_file)
            with open(self.filename, 'w') as f:
                json.dump([task.to_dict() for task in self.tasks], f, indent=2)
        except IOError as e:
            print(f"Error saving tasks: {e}", file=sys.stderr)

    def add_task(self, title: str, priority: str = "medium", due_date: Optional[str] = None):
        """Add a new task with validation."""
        if due_date:
            try:
                datetime.strptime(due_date, "%Y-%m-%d")
            except ValueError:
                raise ValueError("Due date must be in YYYY-MM-DD format")
        task = Task(title, priority, due_date)
        self.tasks.append(task)
        self.save_tasks()
        return task

    def list_tasks(self, status: Optional[str] = None, priority: Optional[str] = None, search: Optional[str] = None) -> List[Task]:
        """List tasks with optional filters and search."""
        filtered = self.tasks
        if status == "completed":
            filtered = [t for t in filtered if t.completed]
        elif status == "pending" or status is None:  # default to pending if not specified
            filtered = [t for t in filtered if not t.completed]
        if priority:
            filtered = [t for t in filtered if t.priority == priority.lower()]
        if search:
            search_lower = search.lower()
            filtered = [t for t in filtered if search_lower in t.title.lower()]
        # Sort by priority then creation time
        prio_order = {"high": 0, "medium": 1, "low": 2}
        filtered.sort(key=lambda t: (prio_order.get(t.priority, 1), t.created_at))
        return filtered

    def complete_task(self, title: str) -> bool:
        """Mark a task as completed by title (case insensitive)."""
        for task in self.tasks:
            if task.title.lower() == title.lower():
                task.completed = True
                self.save_tasks()
                return True
        return False

    def edit_task(self, title: str, new_title: Optional[str] = None, 
                  priority: Optional[str] = None, due_date: Optional[str] = None) -> bool:
        """Edit task by title (case insensitive). Updates provided fields."""
        for task in self.tasks:
            if task.title.lower() == title.lower():
                if new_title is not None:
                    task.title = new_title
                if priority is not None:
                    task.priority = priority.lower()
                if due_date is not None:
                    try:
                        datetime.strptime(due_date, "%Y-%m-%d")
                        task.due_date = due_date
                    except ValueError:
                        raise ValueError("Due date must be in YYYY-MM-DD format")
                self.save_tasks()
                return True
        return False

    def get_stats(self) -> Dict:
        """Return statistics."""
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t.completed)
        overdue = sum(1 for t in self.tasks if t.is_overdue())
        return {
            "total": total,
            "completed": completed,
            "pending": total - completed,
            "overdue": overdue
        }


def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")

    # Add command
    add_p = subparsers.add_parser("add", help="Add a new task")
    add_p.add_argument("title", nargs="+", help="Task title (can be multiple words)")
    add_p.add_argument("--priority", choices=["high", "medium", "low"], default="medium", help="Task priority")
    add_p.add_argument("--due", metavar="YYYY-MM-DD", help="Due date")

    # List command
    list_p = subparsers.add_parser("list", help="List tasks")
    list_p.add_argument("--status", choices=["pending", "completed"], help="Filter by status")
    list_p.add_argument("--priority", choices=["high", "medium", "low"], help="Filter by priority")
    list_p.add_argument("--search", default=None, help="Search term in task title")

    # Complete command
    comp_p = subparsers.add_parser("complete", help="Mark task as complete")
    comp_p.add_argument("title", nargs="+", help="Task title to complete")

    # Edit command
    edit_p = subparsers.add_parser("edit", help="Edit an existing task")
    edit_p.add_argument("title", nargs="+", help="Current task title to edit")
    edit_p.add_argument("--new-title", help="New title for the task")
    edit_p.add_argument("--priority", choices=["high", "medium", "low"], help="New priority")
    edit_p.add_argument("--due", metavar="YYYY-MM-DD", help="New due date")

    # Stats command
    subparsers.add_parser("stats", help="Show statistics")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    manager = TaskManager()

    try:
        if args.command == "add":
            title = " ".join(args.title)
            due = args.due
            task = manager.add_task(title, args.priority, due)
            print(f"✅ Added: {task}")
        elif args.command == "list":
            status = args.status
            prio = args.priority
            search = getattr(args, "search", None)
            tasks = manager.list_tasks(status, prio, search)
            if not tasks:
                print("No tasks found.")
            else:
                console = Console()
                table = Table(title="Task List")
                table.add_column("Status", justify="center", style="cyan")
                table.add_column("Title", style="bold")
                table.add_column("Priority", justify="center")
                table.add_column("Due Date", style="yellow")
                for task in tasks:
                    status_str = "✓" if task.completed else "○"
                    prio_color = "red" if task.priority == "high" else ("yellow" if task.priority == "medium" else "green")
                    prio_str = f"[{prio_color}]{task.priority.upper()}[/{prio_color}]"
                    due_str = task.due_date or "-"
                    if task.is_overdue() and not task.completed:
                        due_str = f"[red]{due_str} [OVERDUE][/red]"
                    table.add_row(status_str, task.title, prio_str, due_str)
                console.print(table)
        elif args.command == "complete":
            title = " ".join(args.title)
            if manager.complete_task(title):
                print(f"✅ Completed: {title}")
            else:
                print(f"❌ Task not found: {title}")
        elif args.command == "edit":
            title = " ".join(args.title)
            new_title = getattr(args, "new_title", None)
            priority = getattr(args, "priority", None)
            due = getattr(args, "due", None)
            if manager.edit_task(title, new_title, priority, due):
                print(f"✅ Updated: {title}")
            else:
                print(f"❌ Task not found: {title}")
        elif args.command == "stats":
            stats = manager.get_stats()
            print("📊 Task Statistics:")
            print(f"  Total: {stats['total']}")
            print(f"  Completed: {stats['completed']}")
            print(f"  Pending: {stats['pending']}")
            if stats['overdue'] > 0:
                print(f"  Overdue: {stats['overdue']}")
    except ValueError as e:
        print(f"❌ Error: {e}")
        return 1
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
